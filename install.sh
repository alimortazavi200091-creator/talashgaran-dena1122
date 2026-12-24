#!/bin/bash
set -e

echo "🔧 نصب ربات دنا..."

# ۱) پایتون
if ! command -v python3 &> /dev/null; then
    echo "❌ پایتون نصب نیست. نصب کن و دوباره اجرا کن."
    exit 1
fi

# ۲) محیط مجازی
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate

# ۳) کتابخانه‌ها
pip install --upgrade pip
pip install -r requirements.txt

# ۴) فایل .env
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "📝 فایل .env ساخته شد — کلیدهای صرافی را داخلش بگذار"
fi

# ۵) اجرا
echo "✅ نصب کامل شد"
echo "برای اجرا:"
echo "  source venv/bin/activate"
echo "  python start_all.py"
