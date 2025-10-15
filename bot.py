from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import os

BOT_TOKEN = os.getenv("8325974239:AAFBOgFxN-6JKy4ix_v89yv8qcjySJQq3M4")  # safer than putting token in code

REPLIES = {
    "giveaway": "0599411601",
    "first person": "0599411601",
    "Drop numbers": "0599411601"
}

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return
    text = update.message.text.lower()

    for word, reply in REPLIES.items():
        if word in text:
            await update.message.reply_text(
                reply,
                reply_to_message_id=update.message.message_id
            )
            break

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), auto_reply))

print("👍")
app.run_polling()