from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters
from datetime import datetime

from flask import Flask
from threading import Thread
import os

# =========================
# CẤU HÌNH
# =========================

TOKEN = "8838024504:AAFIz5yEXfR2GjDV0i03sB7ECBAjgaQIznA"
OWNER_ID = 5846340711

# =========================
# FLASK WEB SERVER CHO RENDER
# =========================

web = Flask(__name__)

@web.route("/")
def home():
    return "Bot is running!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    web.run(host="0.0.0.0", port=port)

# =========================
# TELEGRAM BOT
# =========================

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text

    full_name = user.full_name
    username = f"@{user.username}" if user.username else "Không có"

    current_time = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    # Gửi thông báo cho chủ bot
    await context.bot.send_message(
        chat_id=OWNER_ID,
        text=(
            f"🔔 KHÁCH HÀNG MỚI\n\n"
            f"👤 Tên: {full_name}\n"
            f"📛 Username: {username}\n"
            f"🆔 ID: {user.id}\n"
            f"🕒 Thời gian: {current_time}\n\n"
            f"💬 Nội dung:\n{text}"
        )
    )

    # Trả lời khách
    await update.message.reply_text(
        "👋 Xin chào!\n\n"
        "⏳ Chủ của tôi hiện đang bận.\n"
        "Vui lòng chờ trong giây lát, bạn sẽ được phản hồi sớm nhất."
    )

# =========================
# KHỞI TẠO BOT
# =========================

app = Application.builder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply)
)

print("🤖 Bot đang chạy...")

# Chạy Flask để Render nhận port
Thread(target=run_web).start()

# Chạy Telegram Bot
app.run_polling()