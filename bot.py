from telegram.ext import Updater, CommandHandler

# التوكن بتاع البوت (خليه زي ما هو أو غيريه لو عايزة)
TOKEN = "8259961759:AAGer_zVvM9SGwz7FcFkUIO_d43kgXKVzCU"

# دوال للأوامر
def start(update, context):
    update.message.reply_text("👋 أهلاً بيك في MUST Business Bot\nالبوت ده هيساعدك في مذاكرة مواد البزنس لجامعة ماست\nاكتب /help علشان تعرف كل الأوامر.")

def help_command(update, context):
    update.message.reply_text("📌 قائمة الأوامر:\n/start – بدء المحادثة\n/help – عرض قائمة الأوامر\n/materials – عرض المواد الدراسية\n/about – عن البوت")

def materials(update, context):
    update.message.reply_text("📚 مواد كلية بيزنس – جامعة ماست:\n1. Principles of Management\n2. Accounting\n3. Economics\n4. Marketing\n5. Business Law")

def about(update, context):
    update.message.reply_text("ℹ️ هذا البوت تم إنشاؤه لمساعدة طلبة كلية بيزنس – جامعة ماست على المذاكرة وتنظيم المواد.")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("help", help_command))
    dp.add_handler(CommandHandler("materials", materials))
    dp.add_handler(CommandHandler("about", about))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
