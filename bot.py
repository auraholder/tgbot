import telebot
from telebot import types

TOKEN = "7694362249:AAGACER5Oh2Upo3GW_28jh-QPMQ7u97ulHI"          # BotFather se liya hua token
CHANNEL = "@primexishfaq"  # Apne channel ka @username

bot = telebot.TeleBot(TOKEN)

def is_subscribed(user_id):
    try:
        member = bot.get_chat_member(CHANNEL, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False

@bot.message_handler(commands=['start'])
def start(message):
    if is_subscribed(message.from_user.id):
        bot.send_message(message.chat.id, "🎉 Welcome! You have access to the bot 🚀")
    else:
        markup = types.InlineKeyboardMarkup()
        join_button = types.InlineKeyboardButton("📢 Join Channel", url=f"https://t.me/{CHANNEL[1:]}")
        done_button = types.InlineKeyboardButton("✅ Joined", callback_data="joined")
        markup.add(join_button, done_button)
        bot.send_message(message.chat.id,
                         "⚠️ Please join our channel first to use this bot!",
                         reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "joined")
def joined(call):
    if is_subscribed(call.from_user.id):
        bot.answer_callback_query(call.id, "✅ You have joined!")
        bot.send_message(call.message.chat.id, "Now you can use the bot 🚀")
    else:
        bot.answer_callback_query(call.id, "❌ You have not joined yet!")

print("🤖 Bot is running...")
bot.polling()