import os
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎮 أهلاً بك في Blood Strike Bot!\n\n"
        "/codes - أكواد الاسترداد\n"
        "/events - متابعة الهدايا والفعاليات\n"
        "/uid - معلومات الشحن الرسمي\n"
        "/help - المساعدة"
    )

async def codes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎁 تابع قنوات Blood Strike الرسمية "
        "للحصول على أحدث أكواد الاسترداد."
    )

async def events(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔔 تابع الفعاليات الرسمية داخل اللعبة "
        "للحصول على المكافآت."
    )

async def uid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💰 استخدم UID الخاص بك في متجر الشحن الرسمي فقط."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("codes", codes))
app.add_handler(CommandHandler("events", events))
app.add_handler(CommandHandler("uid", uid))
app.add_handler(CommandHandler("help", help_command))

app.run_polling()
