import os
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# قايمة الكتب - هنبدأ فاضية
books = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلا بيك في بوت كتبي معايا 📚\n"
        "اكتب /help عشان تشوف كل الأوامر"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "الأوامر:\n"
        "/books - عرض كل الكتب\n"
        "/addbook اسم الكتاب - اضافة كتاب\n"
        "/deletebook اسم الكتاب - حذف كتاب\n"
        "/random - كتاب عشوائي\n"
        "/search كلمة - بحث في الكتب\n"
        "/mycount - عدد كتبك"
    )

async def books_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not books:
        await update.message.reply_text("لسه مفيش كتب، ضيف بـ /addbook")
    else:
        text = "📚 كتبك:\n" + "\n".join(f"{i+1}. {b}" for i, b in enumerate(books))
        await update.message.reply_text(text)

async def addbook(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = " ".join(context.args)
    if not name:
        await update.message.reply_text("اكتب اسم الكتاب كده: /addbook هاري بوتر")
        return
    books.append(name)
    await update.message.reply_text(f"تم اضافة: {name} ✅")

async def deletebook(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = " ".join(context.args)
    if name in books:
        books.remove(name)
        await update.message.reply_text(f"تم حذف: {name} 🗑️")
    else:
        await update.message.reply_text("الكتاب ده مش موجود")

async def random_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not books:
        await update.message.reply_text("لسه مفيش كتب")
    else:
        await update.message.reply_text(f"كتاب عشوائي ليك: {random.choice(books)} 🎲")

async def search_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    word = " ".join(context.args).lower()
    found = [b for b in books if word in b.lower()]
    if found:
        await update.message.reply_text("لقيت دول:\n" + "\n".join(found))
    else:
        await update.message.reply_text("ملقيتش حاجة")

async def mycount(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"عندك {len(books)} كتاب 📖")

def main():
    token = os.environ.get("9133772888:AAFMO5eelpGZER4Cq0OtEywXCVmYcN9QUyg")
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("books", books_cmd))
    app.add_handler(CommandHandler("addbook", addbook))
    app.add_handler(CommandHandler("deletebook", deletebook))
    app.add_handler(CommandHandler("random", random_cmd))
    app.add_handler(CommandHandler("search", search_cmd))
    app.add_handler(CommandHandler("mycount", mycount))
    print("البوت شغال...")
    app.run_polling()

if __name__ == "__main__":
    main()
