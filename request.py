#!/usr/bin/env python3
"""نصب پیش‌نیازهای otp_sender.py روی پایتون اندروید (Pydroid 3 / Termux).

کافی است همین فایل را در Pydroid 3 باز کنی و Run بزنی؛ خودش requests را
نصب می‌کند. اگر اینترنت یا pip مشکل داشت، از منوی ⋮ بالای Pydroid →
Pip → Install → requests را دستی نصب کن.

پیش‌نیازها: فقط کتابخانهٔ requests (بقیهٔ ماژول‌ها در خود پایتون هستند).
"""

import importlib
import site
import subprocess
import sys

PACKAGES = [("requests", "requests")]


def add_user_site() -> None:
    try:
        site.addsitedir(site.getusersitepackages())
    except Exception:
        pass


def pip_install(package: str) -> bool:
    """چند روش رایج نصب روی اندروید را به ترتیب امتحان می‌کند."""
    commands = [
        [sys.executable, "-m", "pip", "install", "--user", "--upgrade",
         package],
        [sys.executable, "-m", "pip", "install", "--user",
         "--break-system-packages", package],
        ["pip", "install", "--user", package],
        [sys.executable, "-m", "pip", "install", package],
    ]
    for cmd in commands:
        try:
            print(">", " ".join(cmd))
            if subprocess.call(cmd) == 0:
                return True
        except Exception as e:
            print("   نشد:", e)
    # روش آخر: pip به صورت ماژول پایتون
    try:
        import ensurepip
        ensurepip.bootstrap(user=True)
    except Exception:
        pass
    try:
        import pip
        if pip.main(["install", "--user", package]) == 0:
            return True
    except Exception as e:
        print("   pip.main نشد:", e)
    return False


def main() -> int:
    print("پایتون:", sys.version.split()[0], "|", sys.executable)
    add_user_site()
    ok_all = True
    for module, package in PACKAGES:
        try:
            importlib.import_module(module)
            print(f"[✓] {module} از قبل نصب است.")
            continue
        except ModuleNotFoundError:
            pass
        print(f"[...] نصب {package} ...")
        if not pip_install(package):
            print(f"[✗] نصب {package} نشد.")
            print("    در Pydroid 3: منوی ⋮ بالا → Pip → Install → "
                  f"{package}")
            print("    در Termux: pkg install python python-requests")
            ok_all = False
        add_user_site()
        importlib.invalidate_caches()
    if ok_all:
        print("\nهمهٔ پیش‌نیازها آماده است. حالا otp_sender.py را Run کن.")
        print("اجرا: python otp_sender.py 09xxxxxxxxx 3 1")
    return 0 if ok_all else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(1)
