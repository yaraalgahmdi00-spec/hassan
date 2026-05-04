import instaloader
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

loader = instaloader.Instaloader()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ارسل رابط الريل")

async def download_reel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    
    try:
        shortcode = url.split("/")[-2]
        post = instaloader.Post.from_shortcode(loader.context, shortcode)
        
        loader.download_post(post, target="downloads")
        
        await update.message.reply_text("تم التحميل ✅")
    except:
        await update.message.reply_text("الرابط خطأ ❌")

app = ApplicationBuilder().token("7722335384:AAG42aSj8PHBbT7TTxP3CVQVfp1om2PfTeo").build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, download_reel))

app.run_polling()
