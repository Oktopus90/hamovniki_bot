import telebot
from telebot.types import Message
from config import API_TOKEN

bot = telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=['help', 'start'])
def send_welcome(message: Message):
    bot.reply_to(message, f'Привет!, {message.from_user.first_name}')

@bot.message_handler(func=lambda message: True)
def echo_message(message: Message):
    bot.reply_to(message, message.text)


bot.infinity_polling()
