# 🤖 ربات معاملاتی دنا

## 📁 فایل‌ها

### بک‌اند (Python)
- `any_exchange.py` — اتصال به هر صرافی (ccxt)
- `pro_analyzer.py` — تحلیل تکنیکال حرفه‌ای
- `pro_trader.py` — تصمیم‌گیری معاملاتی
- `risk.py` — مدیریت ریسک (قانون ۱٪)
- `executor.py` — اجرای سفارش
- `sl_guard.py` — ثبت استاپ روی صرافی
- `run_bot.py` — ربات اصلی
- `start_all.py` — شروع کامل سیستم
- `server_pro.py` — API برای موبایل
- `kill_switch.py` — توقف اضطراری (تلگرام)
- `notifier.py` — اعلان تلگرام
- `daily_report.py` — گزارش روزانه
- `portfolio.py` — نمایش موجودی
- `backtest.py` — بک‌تست
- `logs.py` — لاگ فایل

### موبایل (React Native / Expo)
- `ControlPanel.tsx` — پنل کنترل
- `package.json`, `app.json`, `index.js`, `tsconfig.json`, `babel.config.js`, `eas.json`

### استقرار
- `Dockerfile`, `docker-compose.yml`, `dena-bot.service`
- `install.sh`, `requirements.txt`, `.env.example`

## 🚀 نصب سریع

### ۱) بک‌اند
```bash
cd backend
cp .env.example .env
# کلیدهای Testnet را در .env بگذار
bash install.sh
python start_all.py
