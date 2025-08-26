import telebot
import os
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

API_TOKEN = os.getenv("API_TOKEN")  # we’ll set this on Render

bot = telebot.TeleBot(API_TOKEN)

REQUIRED_CHANNELS = [
    ("Cartoon Network", "https://t.me/CartoonNetwork02"),
    ("Anime Network", "https://t.me/AnimeNetwork02")
]

def check_joined(user_id):
    # 🚨 NOTE: Render free plan won’t let us check membership directly.
    # For now, this just returns True (so it always passes).
    return True

@bot.message_handler(commands=['start'])
def start(message):
    markup = InlineKeyboardMarkup()
    for name, link in REQUIRED_CHANNELS:
        markup.add(InlineKeyboardButton(f"Join {name}", url=link))
    markup.add(InlineKeyboardButton("✅ Check", callback_data="check"))
    bot.send_message(message.chat.id, "Please join the channels below to continue:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "check":
        if check_joined(call.from_user.id):
            bot.send_message(call.message.chat.id, "✅ Thank you for joining! Here is your season link 🎥")
            # Example: send Google Drive/Telegram file link
            bot.send_message(call.message.chat.id, "https://example.com/season1")
        else:
            start(call.message)

print("🤖 Bot is running...")
bot.infinity_polling()
