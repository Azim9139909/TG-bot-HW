import telebot, random, os

API_TOKEN = '8368084956:AAFtmnzNBV0SwN4zvkLP4OkyvcdWh-nDxcY'

bot = telebot.TeleBot(API_TOKEN)


# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Hi there, I am your BOT.
I am here to echo your kind words back to you. Just say anything nice and I'll say the exact same thing to you!\
""")

@bot.message_handler(commands=['mem'])
def send_mem(message):
    img_name = random.choice(os.listdir('images'))  # Случайным образом выбираем изображение
    with open(f'images/{img_name}', 'rb') as f:
        # Отправляем фото, выбранное случайным образом
        bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=['go'])
def start_command(message):
    bot.send_message(message.chat.id, "Привет! Используй команду /mem, чтобы получить мем!")

@bot.message_handler(commands=['bottle'])
def send_bottle_making(message):
    bot.send_message(message.chat.id, "You can make a car with bottles and bottle caps, and here is a step by step instuctions:         1; You have to have at least 4 bottle cap, 2 long toothpicks, and and 1 bottle.             2; Then make holes with the tooth picks and put them in the 4 bottle caps")

bot.polling()

# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)


bot.infinity_polling()
