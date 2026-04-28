import requests
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "5054747479:AAFypEbm8AxG2nrCTAu52z41f-uvCPHYtRA"
API_KEY = "693dd47adc1d9e11a5570ff82dd32854"
CHAT_ID = -5234545285

async def send_weather(context: ContextTypes.DEFAULT_TYPE):
    city = "Dnipro"

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ru"
    response = requests.get(url).json()

    if response.get("main"):
        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"]

        text = f"🌍 Днепр\n🌡 {temp}°C\n☁️ {desc}"
    else:
        text = "Ошибка погоды 😢"

    await context.bot.send_message(chat_id=CHAT_ID, text=text)


async def start(update, context):
    await update.message.reply_text("Авто-погода включена ✅")

    # каждые 5 минут
    context.job_queue.run_repeating(send_weather, interval=300, first=0)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()