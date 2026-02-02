import telebot
from telebot import types

TOKEN = '8543699739:AAGs0r1KRbhHiCxC-zgHUznKlgh7Vqa65Y8'
bot = telebot.TeleBot(TOKEN)

# Главное меню
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("Старт")
    btn2 = types.KeyboardButton("О проекте РЖДК")
    btn3 = types.KeyboardButton("Функции в MAX")
    btn4 = types.KeyboardButton("Помощь")
    markup.add(btn1, btn2, btn3, btn4)
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(
        message.chat.id, 
        "Добро пожаловать в систему управления РЖДК!", 
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    if message.text == "Старт":
        bot.send_message(message.chat.id, "Здравствуйте, я будущий бот от РЖДК в MAX")
    
    elif message.text == "О проекте РЖДК":
        bot.send_message(message.chat.id, "🚂 Проект автоматизации железных дорог в 3ds Max.\nЦель: быстрая расстановка путей и составов.")
    
    elif message.text == "Функции в MAX":
        # Создаем встроенные (inline) кнопки под сообщением
        inline_kb = types.InlineKeyboardMarkup()
        inline_kb.add(types.InlineKeyboardButton("Построить путь", callback_data='build_rail'))
        inline_kb.add(types.InlineKeyboardButton("Создать вагон", callback_data='create_vagon'))
        bot.send_message(message.chat.id, "Выберите инструмент для работы в сцене:", reply_markup=inline_kb)
    
    elif message.text == "Помощь":
        bot.send_message(message.chat.id, "Бот находится в разработке. Для связи с автором: @твой_логин")

# Обработка нажатий на кнопки в тексте (inline)
@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    if call.data == 'build_rail':
        bot.answer_callback_query(call.id, "Команда на постройку отправлена в MAX!")
        bot.send_message(call.message.chat.id, "🏗 Инструкция получена: строим рельсошпальную решетку...")
    elif call.data == 'create_vagon':
        bot.send_message(call.message.chat.id, "🚃 Вагон добавлен в очередь на создание.")

if __name__ == "__main__":
    print("Бот в стиле Oriental DV запущен!")
    bot.infinity_polling()
