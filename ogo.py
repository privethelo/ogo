import telebot
import webbrowser
import sqlite3

from telebot import types

bot = telebot.TeleBot('8453411453:AAFksC-FdhH3UmEJDNhDD2Zaper-P6Zn6ro')

video = open("video.mp4", "rb")

@bot.message_handler()
def info(message):
    if message.text.startswith('ого') :
        bot.send_video(message.chat.id, video)
    if message.text.startswith('ogo') :
        bot.send_video(message.chat.id, video)

bot.polling(none_stop=True)
