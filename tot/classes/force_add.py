import sqlite3
import os
from models import Product # اگه ارور ایمپورت داد، مسیر پوشه رو با sys.path تنظیم کن

# مسیر دیتابیس ربات
db_path = os.path.join("tot", "classes", "store.db")
conn = sqlite3.connect(db_path)

# ساخت جدول (اگه نبود)
conn.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price INTEGER NOT NULL,
        stock INTEGER NOT NULL
    )
""")

# اضافه کردن محصول با SQL خام (بدون نیاز به ایمپورت کردن repository)
conn.execute("INSERT INTO products (name, price, stock) VALUES (?, ?, ?)", ("Mouse", 50000, 10))
conn.execute("INSERT INTO products (name, price, stock) VALUES (?, ?, ?)", ("Keyboard", 150000, 5))
conn.commit()

print(f"✅ محصولات با موفقیت به دیتابیس {db_path} اضافه شدند!")
conn.close()