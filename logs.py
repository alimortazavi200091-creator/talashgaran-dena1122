import logging, os
from logging.handlers import RotatingFileHandler

LOG_FILE = "dena.log"
MAX_BYTES = 5 * 1024 * 1024   # 5MB
BACKUPS = 3

def get_logger(name="dena"):
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # فایل
    fh = RotatingFileHandler(LOG_FILE, maxBytes=MAX_BYTES, backupCount=BACKUPS, encoding="utf-8")
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    # کنسول
    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    return logger

log = get_logger()

# نمونه استفاده:
# from logs import log
# log.info("ربات روشن شد")
# log.warning("اتصال قطع")
# log.error("خطا در سفارش")
