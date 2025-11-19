import telebot
import logging
import os
from pytube import YouTube

TELEGRAM_TOKEN = '6573095294:AAFPC1J0-rAvLO01PLo1WYxdWS8N9xO148c'

logging.basicConfig(level=logging.INFO)
# logging.basicConfig(le)
logger = logging.getLogger(__name__)

bot = telebot.TeleBot(TELEGRAM_TOKEN)


@bot.message_handler(commands=["start"])
def cmd_start(message):
    bot.reply_to(
        message, "Hola, bienvenido a su bot.Inserte el enlace de archievo que desea descargar")


@bot.message_handler(commands=["ayuda"])
def cmd_ayuda(message):
    bot.reply_to(
        message, "Este bot se creo con el objetivo de poder ser capaz de descargar los enlaces de un link de YouTube q usted le envie")


# Maneja los mensajes con enlaces de YouTube
@bot.message_handler(regexp=r'(http(s)?:\/\/)?(www\.)?(youtube\.com|youtu\.be)\/')
def download_video(message):
    # Obtén el enlace del mensaje
    url = message.text

    try:
        # bot.send_message(message, "Estamos procesando su enlace")
        # Crea una instancia de YouTube y obtén el video
        yt = YouTube(url)
        video = yt.streams.get_highest_resolution()

        # Descarga el video
        video.download()
        video_path = video.default_filename

        # Envía el video como respuesta al mensaje
        bot.send_video(message.chat.id, open(video_path, 'rb'))

        # Elimina el video descargado del sistema local
        # os.remove(video_path)

    except Exception as e:
        logger.error(str(e))
        bot.reply_to(
            message, 'Ha ocurrido un error al descargar el video. Por favor, intenta de nuevo.')


@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, message.text)


if __name__ == '__main__':
    print("se esta iniciando el bot")
    bot.set_my_commands([
        telebot.types.BotCommand("/start", "Iniciar bor"),
        telebot.types.BotCommand("/ayuda", "Mostar ayuda")
    ])
    bot.infinity_polling()
