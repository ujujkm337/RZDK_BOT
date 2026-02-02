import telebot
from telebot import types

# Твой токен уже здесь
TOKEN = '8543699739:AAGs0r1KRbhHiCxC-zgHUznKlgh7Vqa65Y8'
bot = telebot.TeleBot(TOKEN)

# Обработка команды /start
@bot.message_handler(commands=['start'])
def welcome(message):
    # Создаем клавиатуру с кнопкой
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_start = types.KeyboardButton("Старт")
    markup.add(btn_start)
    
    bot.send_message(
        message.chat.id, 
        "Система РЖДК приветствует вас! Нажмите кнопку для проверки связи.", 
        reply_markup=markup
    )

# Логика кнопки "Старт"
@bot.message_handler(func=lambda message: message.text == "Старт")
def rjdk_hello(message):
    bot.send_message(message.chat.id, "Здравствуйте, я будущий бот от РЖДК в MAX")

# Запуск
if __name__ == "__main__":
    print("Бот РЖДК запущен и готов к работе!")
    bot.infinity_polling()
