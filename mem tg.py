import telebot
import random
import os

TOKEN = '7507910113:AAHnTMYvMrtJLlW9wVfYTNFdOjv6qYhkk90'
bot = telebot.TeleBot(TOKEN)

UPLOAD_FOLDER = "D:/pythonproject/mems/"

memes = ["1.jpg", "2.jpg", "3.jpg", "4.jpg"]
reactions = ["Ого, це топ!", "Ха-ха, крутяк!", "Щось таке я вже бачив... 😏("]

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.reply_to(message, "Привіт це бот мемів! Команди: /count,/photo,/meme")

@bot.message_handler(commands=['count'])
def count_mem(message):
    bot.reply_to(message, f"Всього мемів: {len(os.listdir(UPLOAD_FOLDER))}")


@bot.message_handler(content_types=['photo'])
def receive_meme(message):
    file_info = bot.get_file(message.photo[-1].file_id)

    downloaded_file = bot.download_file(file_info.file_path)

    file_name = str(len(os.listdir(UPLOAD_FOLDER)) + 1) + ".jpg"
    with open(UPLOAD_FOLDER + file_name, 'wb') as new_file:
        new_file.write(downloaded_file)

    memes.append(file_name)


    bot.reply_to(message, f"{random.choice(reactions)}\nМем отримано і збережено!")

@bot.message_handler(commands=['meme'])
def send_random_meme(message):
    if os.listdir(UPLOAD_FOLDER):
        meme = random.choice(os.listdir(UPLOAD_FOLDER))
        with open(UPLOAD_FOLDER + meme, 'rb') as photo:
            bot.send_photo(message.chat.id, photo)
            bot.send_message(message.chat.id, "Тобі сподобався мем? так-👍, ні-👎")
        if message.text == '👍':
                bot.reply_to(message, "Радий, що сподобалось! 😊")
        elif message.text == '👎':
                bot.reply_to(message, "Шкода 😢, спробую знайти щось краще наступного разу!")
    else:
        bot.reply_to(message, "Мемів поки немає :(")


bot.polling()