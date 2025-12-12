import telebot
import webbrowser
from telebot import types
import sqlite3

from telebot.types import InlineKeyboardButton







bot = telebot.TeleBot(token='8476013416:AAHgKRvFmX8VuPe0xVWya4McKcuExDT_g9I')
name = "None"







@bot.message_handler(commands=['start'])
def start(message):
    conn = sqlite3.connect('tgtest1.sql')
    cur= conn.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS users (id int auto_incriment primary key, name varchar(50), password varchar(50))")
    conn.commit()
    cur.close()
    conn.close()

    bot.send_message(message.chat.id, 'напиши свое имя, кентафурик')
    bot.register_next_step_handler(message,user_name)
def user_name(message):
    global name
    name = message.text.strip()
    bot.send_message(message.chat.id, 'пороль въебашь')
    bot.register_next_step_handler(message, user_pass)
def user_pass(message):
    password = message.text.strip()

    conn = sqlite3.connect('tgtest1.sql')
    cur= conn.cursor()
    cur.execute('INSERT INTO users (name, password) VALUES ("%s", "%s")' % (name, password))
    conn.commit()
    cur.close()
    conn.close()

    markup = types.InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("Список пользователей", callback_data='users'))
    bot.send_message(message.chat.id, "Ебать у тебя получилось зарегистрироваться ☠️", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    conn = sqlite3.connect('tgtest1.sql')
    cur = conn.cursor()
    cur.execute('SELECT * FROM users ')
    users = cur.fetchall()

    info = ''
    for el in users:
        info += f'Имя: {el[1]}, пароль: {el[2]}\n'

    cur.close()
    conn.close()

    bot.send_message(call.message.chat.id, info)

@bot.message_handler(content_types=['photo'])
def get_photo(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('члены?', url='https://ru.wikipedia.org/wiki/%D0%A7%D0%BB%D0%B5%D0%BD%D1%8B'))
    markup.add(types.InlineKeyboardButton('нахуй удалить это позорище', callback_data= 'delete'))
    bot.reply_to(message, "фу блять", reply_markup = markup)

@bot.callback_query_handler(func=lambda call: True)
def callback_message(callback):
    if callback.data == 'delete':
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)

bot.polling(none_stop=True)