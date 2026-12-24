from daily_report import add_trade, scheduler, build_report
import threading

# این فایل را در executor.py یا server_pro.py import کن
# هر بار معامله بسته شد: add_trade(pnl)

def start_scheduler(hour=23):
    threading.Thread(target=scheduler, args=(hour,), daemon=True).start()

def on_trade_close(pnl):
    add_trade(pnl)
