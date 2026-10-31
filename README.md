<h1 align="center">Python Practice & Store System</h1>

<div dir='rtl'>

یک پروژه جامع پایتون شامل تمرین‌ها، اتصال به دیتابیس SQLite، وب‌سرویس FastAPI و ربات تلگرام فروشگاهی.

## پیشنیازها

- Python 3.10+
- pytest
- fastapi
- python-telegram-bot

## نصب

```bash
pip install pytest
```

## اجرای تست ها
```bash
pytest -v 
```
## ساختار

- `practice/`— تمرین های پایه
- `prime/` — تابع is_prime و تستها
- `test_analyze/` — تابع analyze و تست ها
- `db.py` — توابع sqlite3

## چی یادگرفتم
- نوشتن توابع قابل تست با type hint 
- استفاده از pytest برای تست واحد
- عملیات پایه CRUD با SQLite3