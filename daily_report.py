import time, json, os
from datetime import datetime, date
from notifier import send

REPORT_FILE = "daily_stats.json"

def load_stats():
    if os.path.exists(REPORT_FILE):
        with open(REPORT_FILE, "r") as f:
            return json.load(f)
    return {"date": str(date.today()), "trades": 0, "wins": 0,
            "losses": 0, "profit": 0.0, "loss": 0.0}

def save_stats(stats):
    with open(REPORT_FILE, "w") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)

def add_trade(pnl):
    stats = load_stats()
    today = str(date.today())
    if stats["date"] != today:
        stats = {"date": today, "trades": 0, "wins": 0,
                 "losses": 0, "profit": 0.0, "loss": 0.0}
    stats["trades"] += 1
    if pnl >= 0:
        stats["wins"] += 1
        stats["profit"] += pnl
    else:
        stats["losses"] += 1
        stats["loss"] += abs(pnl)
    save_stats(stats)

def build_report():
    s = load_stats()
    net = s["profit"] - s["loss"]
    wr = (s["wins"] / s["trades"] * 100) if s["trades"] else 0
    return (
        f"📊 گزارش روزانه ربات دنا\n"
        f"📅 تاریخ: {s['date']}\n"
        f"🔁 تعداد معاملات: {s['trades']}\n"
        f"✅ برد: {s['wins']} | ❌ باخت: {s['losses']}\n"
        f"🎯 نرخ برد: {wr:.1f}%\n"
        f"💰 سود: {s['profit']:.2f}\n"
        f"💸 ضرر: {s['loss']:.2f}\n"
        f"📈 خالص: {net:+.2f}"
    )

def scheduler(report_hour=23):
    while True:
        now = datetime.now()
        if now.hour == report_hour and now.minute == 0:
            send(build_report())
            time.sleep(3600)
        time.sleep(30)

if __name__ == "__main__":
    send(build_report())
