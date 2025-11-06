import telebot
from telebot.types import Message, ReplyKeyboardMarkup, KeyboardButton
import requests
from config import API_TOKEN


bot = telebot.TeleBot(API_TOKEN)


# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message: Message):
    first_text = f'Привет, {message.from_user.first_name}'
    bot.reply_to(message, first_text, )






# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True, content_types=['text'])
def echo_message(message: Message):
    text = message.text
    word_count = ('Number of words: ') + str(text.count(" ") + 1)
    sumbol_count = ('Number of sumbols: ') + str(len(text))
    new_text = word_count + ('\n') + sumbol_count
    bot.reply_to(message, new_text)


#bot.infinity_polling()

r = requests.get('https://www.boredapi.com/api/activity')
print(r.json())
