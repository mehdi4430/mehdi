#!/usr/bin/env python3
"""
service_monitor.py — availability checks for the API hosts behind the OTP stack.

One GET per host. No credentials, no payloads, no SMS to anyone: this only asks
"does the host answer" so a dead service shows up before a user notices.

    any HTTP response below 500  -> host is alive (401/403/404 included)
    5xx or a transport error     -> host is down (degrades to "degraded" on 5xx)

State lives in a small JSON file, so each cycle reports transitions
(down, recovered) instead of the same line over and over. Exit code is 1 when
something is down, which is what makes a CI run go red.

    python3 service_monitor.py                  # one pass, table, state saved
    python3 service_monitor.py --watch --interval 300
    python3 service_monitor.py --only digikala,snapp_dr --timeout 5
    python3 service_monitor.py --json > report.json

Alerts go to ALERT_WEBHOOK when it is set (Slack, Discord, Google Chat and
most bots all accept {"text": "..."} on a POST).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# ──────────────────────────────────────────────────────────────────────────────
# registry — adding a service is one line: name -> base URL (a path is fine too)
# ──────────────────────────────────────────────────────────────────────────────
SERVICES: dict[str, str] = {
    "abantether": "https://api.abantether.com",
    "achareh": "https://api.achareh.co",
    "activecleaners": "https://uapi.activecleaners.ir",
    "alibaba": "https://ws.alibaba.ir",
    "alldigitall": "https://api.alldigitall.ir",
    "alopeyk": "https://api.alopeyk.com",
    "andre": "https://andre.shop",
    "arjmand": "https://www.arjmandpub.com",
    "arvand": "https://arvandguarantee.shop",
    "arzplus": "https://api.arzplus.net",
    "arzunex": "https://arzunex.ir",
    "attaryalibaba": "https://attaryalibaba.com",
    "azkivam": "https://api.azkivam.com",
    "azno": "https://api-main.azno.space",
    "basalam": "https://services.basalam.com",
    "bimeh": "https://coreapi.bimeh.com",
    "bimehland": "https://bimehland.com",
    "bimeparsian": "https://bimeparsian.com",
    "bornosmode": "https://bornosmode.com",
    "buybest": "https://buybestelectronic.com",
    "cartesabz": "https://cartesabz.net",
    "catering": "https://cateringclassic.com",
    "chapmatin": "https://www.chapmatin.com",
    "charsooq": "https://app.charsooq.com",
    "dadlisan": "https://dadlisan.com",
    "daneshjookit": "https://daneshjookit.com",
    "darunet": "https://darunet.com",
    "dgshahr": "https://lend-b.dgshahr.com",
    "didar24": "https://didar24.com",
    "digikala": "https://api.digikala.com",
    "divar": "https://api.divar.ir",
    "drsaina": "https://www.drsaina.com",
    "drto": "https://api.doctoreto.com",
    "ebimename": "https://ebimename.com",
    "f4k": "https://api.f4k.ir",
    "faradars": "https://faradars.org",
    "gap": "https://core.gap.im",
    "ibime": "https://api.ibime.com",
    "ickala": "https://ickala.com",
    "irantic": "https://www.irantic.com",
    "iticket": "https://api.iticket.ir",
    "jabama": "https://gw.jabama.com",
    "janebi": "https://janebi.com",
    "karnameh": "https://api-gw.karnameh.com",
    "khodro45": "https://khodro45.com",
    "luxirana": "https://luxirana.com",
    "malltina": "https://api.malltina.com",
    "masterkala": "https://masterkala.com",
    "mek": "https://www.hamrah-mechanic.com",
    "milli_gold": "https://milli.gold",
    "motorbargh": "https://motorbargh.shop",
    "mydigipay": "https://api.mydigipay.com",
    "namatek": "https://proback.namatek.com",
    "nazarkade": "https://nazarkade.com",
    "nobat": "https://api.nobat.ir",
    "okala": "https://apigateway.okala.com",
    "ompfinex": "https://api.ompfinex.com",
    "otaghak": "https://core.otaghak.com",
    "padmira": "https://padmira.ir",
    "pinket": "https://pinket.com",
    "pindo": "https://api.pindo.ir",
    "plaza": "https://plazadigital.ir",
    "qazvinfood": "https://api-prod.qazvinfood.com",
    "qeshminora": "https://qeshminora.com",
    "raastin": "https://api.raastin.com",
    "raheeno": "https://www.raheeno.com",
    "ravanamooz": "https://ravanamooz.ir",
    "ravandarman": "https://papi.ravandarman.com",
    "riiha": "https://www.riiha.ir",
    "saalambaba": "https://saalambaba.com",
    "sarmayex": "https://api.sarmayex.com",
    "shahrfarsh": "https://shahrfarsh.com",
    "sheypoor": "https://www.sheypoor.com",
    "shiva": "https://shivapsy.ir",
    "sibapp": "https://api.sibapp.net",
    "sibche": "https://api.sibche.com",
    "snapp_dr": "https://api.snapp.doctor",
    "sorrad": "https://sorrad.ir",
    "t4f": "https://www.t4f.ir",
    "tecsho": "https://tecsho.com",
    "tetherland": "https://service.tetherland.com",
    "theshoes": "https://theshoes.ir",
    "torob": "https://api.torob.com",
    "twox": "https://api.twox.ir",
    "ubitex": "https://api.ubitex.io",
    "vakiljo": "https://vakiljo.ir",
    "yaniperfume": "https://yaniperfume.com",
    "zarinplus": "https://api.zarinplus.com",
}

UA = "Mozilla/5.0 (compatible; service-monitor/1.0; +uptime)"
ALERT_WEBHOOK = os.getenv("ALERT_WEBHOOK", "").strip()
DEFAULT_STATE = Path(os.getenv("MONITOR_STATE", "monitor_state.json"))
C_OK, C_DOWN, C_WARN, C_DIM, C_END = "\033[32m", "\033[31;1m", "\033[33m", "\033[2m", "\033[0m"


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


@dataclass(slots=True)
class Result:
    name: str
    base: str
    ok: bool
    code: int | None = None
    ms: int | None = None
    error: str | None = None


# ──────────────────────────────────────────────────────────────────────────────
# one check
# ──────────────────────────────────────────────────────────────────────────────
def build_session(concurrency: int) -> requests.Session:
    """One session for the whole cycle: the connection pool is shared, not rebuilt."""
    retry = Retry(
        total=1,
        backoff_factor=0.4,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset({"GET", "HEAD"}),
        raise_on_status=False,
    )
    session = requests.Session()
    adapter = HTTPAdapter(max_retries=retry, pool_connections=concurrency, pool_maxsize=concurrency)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    session.headers["User-Agent"] = UA
    return session


def probe(session: requests.Session, name: str, base: str, timeout: float) -> Result:
    started = time.perf_counter()
    try:
        resp = session.get(base, timeout=(min(timeout, 5.0), timeout), allow_redirects=True)
    except requests.RequestException as exc:
        elapsed = int((time.perf_counter() - started) * 1000)
        return Result(name, base, ok=False, ms=elapsed, error=type(exc).__name__)

    elapsed = int((time.perf_counter() - started) * 1000)
    if resp.status_code >= 500:
        return Result(name, base, ok=False, code=resp.status_code, ms=elapsed, error="HTTP 5xx")
    return Result(name, base, ok=True, code=resp.status_code, ms=elapsed)


def check_all(targets: dict[str, str], *, timeout: float, concurrency: int) -> list[Result]:
    session = build_session(concurrency)
    try:
        with ThreadPoolExecutor(max_workers=concurrency) as pool:
            futures = {pool.submit(probe, session, name, base, timeout): name for name, base in targets.items()}
            results = [future.result() for future in as_completed(futures)]
    finally:
        session.close()
    return sorted(results, key=lambda r: r.name)


# ──────────────────────────────────────────────────────────────────────────────
# state + alerts
# ──────────────────────────────────────────────────────────────────────────────
def load_state(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text("utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_state(path: Path, state: dict[str, dict]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True), "utf-8")
    except OSError as exc:
        print(f"  (state not saved: {exc})", file=sys.stderr)


def notify(text: str) -> None:
    print(text, file=sys.stderr, flush=True)
    if not ALERT_WEBHOOK:
        return
    try:
        requests.post(ALERT_WEBHOOK, json={"text": text}, timeout=10)
    except requests.RequestException as exc:
        print(f"  (webhook failed: {type(exc).__name__})", file=sys.stderr)


def apply_transitions(results: list[Result], state: dict[str, dict]) -> list[str]:
    """Fold this cycle into the state and return only what changed."""
    alerts: list[str] = []
    stamp = now()

    for r in results:
        previous = state.get(r.name) or {}
        was_ok = previous.get("ok")
        fails = 0 if r.ok else int(previous.get("fails", 0)) + 1

        if r.ok and was_ok is False:
            alerts.append(f"RECOVERED  {r.name}  {r.base}  {r.ms}ms after {previous.get('fails', '?')} failed checks")
        elif not r.ok and was_ok is not False:
            detail = r.error or (f"HTTP {r.code}" if r.code else "unknown")
            streak = "first failure" if fails <= 1 else f"{fails} in a row"
            alerts.append(f"DOWN       {r.name}  {r.base}  {detail}  ({streak})")

        state[r.name] = {
            "ok": r.ok,
            "fails": fails,
            "code": r.code,
            "ms": r.ms,
            "error": r.error,
            "checked_at": stamp,
            "base": r.base,
        }

    return alerts


# ──────────────────────────────────────────────────────────────────────────────
# output
# ──────────────────────────────────────────────────────────────────────────────
def print_table(results: list[Result], *, quiet: bool) -> None:
    width = max((len(r.name) for r in results), default=8)
    if not quiet:
        print(f"{'SERVICE'.ljust(width)}  {'STATE':<6}  CODE  LATENCY  NOTE")
    for r in results:
        if quiet and r.ok:
            continue
        colour, state = (C_OK, "ok") if r.ok else (C_DOWN, "DOWN")
        code = str(r.code) if r.code is not None else "-"
        latency = f"{r.ms}ms" if r.ms is not None else "-"
        note = f"{C_DIM}{r.error}{C_END}" if r.error else ""
        print(f"{r.name.ljust(width)}  {colour}{state:<6}{C_END}  {code:<4}  {latency:>7}  {note}")

    down = sum(1 for r in results if not r.ok)
    slowest = max((r for r in results if r.ms is not None), key=lambda r: r.ms, default=None)
    print(
        f"{C_DIM}-- {len(results) - down}/{len(results)} up"
        + (f", {down} down{C_END}" if down else f"{C_END}")
        + (f"{C_DIM}  (slowest: {slowest.name} {slowest.ms}ms){C_END}" if slowest else "")
    )


def run_cycle(targets: dict[str, str], args: argparse.Namespace, state: dict[str, dict]) -> int:
    started = time.perf_counter()
    results = check_all(targets, timeout=args.timeout, concurrency=args.concurrency)
    alerts = apply_transitions(results, state)
    save_state(args.state, state)

    for alert in alerts:
        notify(alert)

    if args.json:
        print(json.dumps([asdict(r) for r in results], ensure_ascii=False, indent=2))
    else:
        print_table(results, quiet=args.quiet)

    if not args.json:
        print(f"{C_DIM}-- {time.strftime('%H:%M:%S')} · {time.perf_counter() - started:.1f}s{C_END}")

    return 0 if all(r.ok for r in results) else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Availability checks for the OTP stack's API hosts.")
    parser.add_argument("--timeout", type=float, default=8.0, metavar="SEC", help="per-check timeout (default 8)")
    parser.add_argument("--concurrency", type=int, default=16, metavar="N", help="parallel checks (default 16)")
    parser.add_argument("--only", metavar="A,B", help="check just these services")
    parser.add_argument("--skip", metavar="A,B", help="skip these services")
    parser.add_argument("--state", type=Path, default=DEFAULT_STATE, help="state file (default monitor_state.json)")
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    parser.add_argument("--quiet", action="store_true", help="print only failures")
    parser.add_argument("--watch", action="store_true", help="keep checking")
    parser.add_argument("--interval", type=float, default=300.0, metavar="SEC", help="seconds between cycles (default 300)")
    args = parser.parse_args(argv)

    targets = dict(SERVICES)
    if args.only:
        wanted = {name.strip() for name in args.only.split(",")}
        unknown = wanted - targets.keys()
        if unknown:
            parser.error(f"unknown service(s): {', '.join(sorted(unknown))}")
        targets = {name: base for name, base in targets.items() if name in wanted}
    if args.skip:
        for name in {name.strip() for name in args.skip.split(",")}:
            targets.pop(name, None)
    if not targets:
        parser.error("nothing left to check")

    state = load_state(args.state)

    if not args.watch:
        return run_cycle(targets, args, state)

    print(f"{C_DIM}watching {len(targets)} services every {args.interval:g}s · state {args.state}{C_END}")
    exit_code = 0
    try:
        while True:
            cycle_started = time.perf_counter()
            exit_code = run_cycle(targets, args, state)
            time.sleep(max(0.0, args.interval - (time.perf_counter() - cycle_started)))
    except KeyboardInterrupt:
        print(f"{C_DIM}stopped{C_END}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
