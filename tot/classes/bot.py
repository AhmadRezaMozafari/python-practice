import os
import sqlite3
db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "store.db")
conn = sqlite3.connect(db_path)
from main import init_db
from telegram.request import HTTPXRequest
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# ایمپورت کردن توابع دیتابیس خودت
from repository import get_all_products

# توکنی که از BotFather گرفتی رو اینجا بذار:
TOKEN = "9037439729:AAEp0IcgC73_viVcl_-CqQOWmMME1DkmIZE"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "store.db")
# تابعی که وقتی کاربر /start میزنه اجرا میشه
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛒 مشاهده محصولات", callback_data='show_products')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "سلام! به فروشگاه ما خوش آمدید.\nبرای دیدن محصولات روی دکمه زیر بزنید:",
        reply_markup=reply_markup
    )

# تابعی که وقتی کاربر روی دکمه‌ها کلیک میکنه اجرا میشه
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'show_products':
        conn = sqlite3.connect(DB_PATH)
        products = conn.execute("SELECT id, name, price, stock FROM products").fetchall()
        conn.close()

        if not products:
            await query.edit_message_text("❌ در حال حاضر هیچ محصولی موجود نیست.")
            return

        keyboard = []
        for p in products:
            p_id, p_name, p_price, p_stock = p
            if p_stock > 0:
                btn_text = f"🛍️ {p_name} | {p_price:,} تومان"
                keyboard.append([InlineKeyboardButton(btn_text, callback_data=f"buy_{p_id}")])

        if not keyboard:
            await query.edit_message_text("❌ همه محصولات تمام شده‌اند.")
            return

        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "📦 لطفاً یک محصول را برای خرید انتخاب کنید:", 
            reply_markup=reply_markup
        )

    elif query.data.startswith('buy_'):
        product_id = int(query.data.split('_')[1])
        
        conn = sqlite3.connect(DB_PATH)
        row = conn.execute("SELECT name, price, stock FROM products WHERE id = ?", (product_id,)).fetchone()

        if not row:
            await query.message.reply_text("❌ محصول پیدا نشد.")
            conn.close()
            return

        p_name, p_price, p_stock = row

        if p_stock <= 0:
            await query.message.reply_text(f"❌ متاسفانه {p_name} تمام شده است.")
        else:
            conn.execute("UPDATE products SET stock = stock - 1 WHERE id = ?", (product_id,))
            conn.commit()
            
            await query.message.reply_text(
                f"✅ شما یک {p_name} خریدید!\n"
                f"💰 مبلغ پرداختی: {p_price:,} تومان\n"
                f"📦 موجودی باقی‌مانده: {p_stock - 1} عدد"
            )

        conn.close()

# تابع اصلی برای اجرای ربات
def main():
    print("turning on..")
    PROXY_URL = "http://127.0.0.1:10808"
    request = HTTPXRequest(proxy=PROXY_URL)
    app = Application.builder()\
    .token(TOKEN)\
    .request(request)\
    .get_updates_request(request)\
    .build()
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    print('Bot is working now go and send /start')
    app.run_polling()

if __name__ == '__main__':
    main()