import os
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")

REQUIRED_CHANNELS = [
    {"name": "Channel 1", "username": "@onlyfansdownloaderph"},
    {"name": "Channel 2", "username": "@examplechannel"},  # قابل تغییر
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_name = update.effective_user.first_name

    member_status = []
    for ch in REQUIRED_CHANNELS:
        try:
            member = await context.bot.get_chat_member(ch["username"], user_id)
            member_status.append(member.status in ["member", "creator", "administrator"])
        except:
            member_status.append(False)

    if all(member_status):
        await update.message.reply_text(
            f"✅ خوش اومدی {user_name}!\n\nویدیوی شما آماده‌ست.",
        )
        # اینجا ویدیو رو بفرست یا لینک بده
    else:
        buttons = [
            [InlineKeyboardButton(f"عضویت در {ch['name']}", url=f"https://t.me/{ch['username'][1:]}")]
            for ch in REQUIRED_CHANNELS
        ]
        await update.message.reply_text(
            "🔒 برای دریافت ویدیو، لطفاً در کانال‌های زیر عضو شو:",
            reply_markup=InlineKeyboardMarkup(buttons),
        )

if __name__ == "__main__":
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()
