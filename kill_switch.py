import os, requests, time
from notifier import send

TG_TOKEN = os.getenv("TG_TOKEN", "")
TG_CHAT  = os.getenv("TG_CHAT", "")
STOP_FILE = "STOP"

def stop_now(reason="دستی"):
    with open(STOP_FILE, "w") as f:
        f.write(reason)
    send(f"🛑 توقف اضطراری ربات: {reason}")

def is_stopped():
    return os.path.exists(STOP_FILE)

def resume():
    if os.path.exists(STOP_FILE):
        os.remove(STOP_FILE)
        send("✅ ربات دوباره فعال شد")

def check_telegram():
    """اگر کاربر در تلگرام /stop فرستاد، ربات متوقف شود."""
    if not TG_TOKEN:
        return
    try:
        r = requests.get(
            f"https://api.telegram.org/bot{TG_TOKEN}/getUpdates",
            timeout=5,
        ).json()
        for u in r.get("result", []):
            msg = u.get("message", {}).get("text", "").strip().lower()
            if msg in ("/stop", "stop"):
                stop_now("تلگرام")
            elif msg in ("/start", "resume"):
                resume()
    except Exception:
        pass

def watch(interval=5):
    """در پس‌زمینه تلگرام را چک می‌کند."""
    while True:
        check_telegram()
        time.sleep(interval)
