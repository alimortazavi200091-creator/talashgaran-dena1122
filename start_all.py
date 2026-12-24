import threading
from logs import log
from kill_switch import watch, is_stopped, stop_now
from notifier import send
from run_bot import run as run_bot
from report_hook import start_scheduler

def safe_bot():
    while True:
        if is_stopped():
            log.warning("ربات متوقف است — در انتظار فعال‌سازی")
            import time; time.sleep(10)
            continue
        try:
            run_bot()
        except Exception as e:
            log.error(f"خطای ربات: {e}")
            send(f"❌ خطای ربات: {e}")
            import time; time.sleep(30)

if __name__ == "__main__":
    log.info("🚀 شروع کامل سیستم دنا")
    send("🚀 ربات دنا روشن شد")

    # ۱) نگهبان توقف اضطراری
    threading.Thread(target=watch, daemon=True).start()

    # ۲) گزارش روزانه
    start_scheduler(hour=23)

    # ۳) ربات اصلی
    safe_bot()
