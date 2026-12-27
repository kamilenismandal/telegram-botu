import os

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes


async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Pong!")


async def suprise(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("https://www.youtube.com/watch?v=XNQhDl4a9Ko")


app = Application.builder().token("TERM{git_geçmişinde_api_anahtarı}").build()
app.add_handler(CommandHandler("ping", ping))
app.add_handler(CommandHandler("suprise", suprise))
app.run_polling()
