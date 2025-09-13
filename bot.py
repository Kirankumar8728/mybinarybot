import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome = (
        "📊 Welcome to My Binary Info Bot!\n\n"
        "I provide demo signals and educational content about binary trading like Quotex, Binomo, Pocket Option.\n"
        "⚠️ Disclaimer: This bot is for informational purposes only.\n\n"
        "💡 Join our free channel for more signals and updates!"
    )
    keyboard = [
        [InlineKeyboardButton("Join Our Channel 🔗", url="https://t.me/deriv_signals_2025")],
        [InlineKeyboardButton("View Learning Resources 📚", url="https://t.me/deriv_signals_2025")]
    ]
    await update.message.reply_text(welcome, reply_markup=InlineKeyboardMarkup(keyboard))

def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN environment variable not set")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()
