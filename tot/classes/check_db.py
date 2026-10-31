import sqlite3
import os

# مسیر دقیقی که ربات ازش میخونه
bot_db_path = os.path.join("tot", "classes", "store.db")

print(f"🔍 چک کردن مسیر: {bot_db_path}")
conn = sqlite3.connect(bot_db_path)

try:
    # گرفتن لیست محصولات از این دیتابیس
    products = conn.execute("SELECT * FROM products").fetchall()
    print(f"📦 محصولات داخل این دیتابیس: {products}")
except Exception as e:
    print(f"❌ خطا: {e}")

conn.close()