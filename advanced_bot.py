# advanced_bot.py
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes, CallbackQueryHandler

# 🔑 التوكن من BotFather
TOKEN = "8406828155:AAHgBeMwj6RGfLXM_grqoyBB1wG-VfkhKxs"

# 📌 هنا حط GROUP_ID بتاع الجروب بتاعك
GROUP_ID = -5203726390  # استبدل بالرقم الصحيح بعد ما تجيبه

# 🗂️ خزن العلاقة بين الرسائل والمستخدمين
message_user_map = {}  # message_id: user_id

# -------------------------------
# 1️⃣ جزء إرسال الرسائل للجروب مع زرار للرد
# -------------------------------
async def forward_to_group(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text

    if GROUP_ID is None:
        # لو لسه معرفتش الرقم، اطبع الـ chat_id هنا
        print(f"Chat title: {update.message.chat.title}")
        print(f"Chat ID: {update.message.chat.id}")
        await update.message.reply_text("📌 هذا الرقم هو الـ GROUP_ID، انسخه وحطه في الكود")
        return

    keyboard = [
        [InlineKeyboardButton("رد على المرسل", callback_data=str(user.id))]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    sent_message = await context.bot.send_message(
        chat_id=GROUP_ID,
        text=f"📩 رسالة جديدة من مستخدم مجهول:\n\n{text}",
        reply_markup=reply_markup
    )

    message_user_map[sent_message.message_id] = user.id

# -------------------------------
# 2️⃣ جزء الرد على المستخدم من الجروب
# -------------------------------
async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = int(query.data)

    await context.bot.send_message(
        chat_id=user_id,
        text=f"📬 الرد من الجروب"
    )

    await query.message.reply_text("✅ تم إرسال الرد للمرسل")

# -------------------------------
# 3️⃣ إعداد البوت
# -------------------------------
app = ApplicationBuilder().token(TOKEN).build()

# أي رسالة من المستخدمين (غير أوامر) تتبعت للجروب
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_to_group))

# أي ضغطة زرار للرد
app.add_handler(CallbackQueryHandler(button_callback))

print("Advanced Bot running...")
app.run_polling()