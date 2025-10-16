import telebot
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# === ТВОИ ДАННЫЕ ===
BOT_TOKEN = "8293920433:AAGrxVd3Qif7mGYXDGieY9mb0tr-7olrUDM"
USERNAME = "Fnnl"
PASSWORD = "sawuzkil120"
SERVER_NAME = "https://aternos.org/server/"  # как указано в URL Aternos

# === НАСТРОЙКА БРАУЗЕРА ===
chrome_options = Options()
chrome_options.add_argument("--headless")  # без окна браузера
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

bot = telebot.TeleBot(BOT_TOKEN)

def start_aternos():
    """Запускает сервер Aternos и возвращает статус"""
    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://aternos.org/go/")

    # === ВХОД В АККАУНТ ===
    driver.find_element(By.NAME, "user").send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "button[type=submit]").click()
    time.sleep(5)

    # === ПЕРЕХОД НА СТРАНИЦУ СЕРВЕРА ===
    driver.get(f"https://aternos.org/server/{SERVER_NAME}/")
    time.sleep(5)

    try:
        # Кнопка "Start"
        start_button = driver.find_element(By.CSS_SELECTOR, ".server-start")
        start_button.click()
        bot_status = "🚀 Сервер запускается..."
        time.sleep(15)

        # Проверяем статус сервера
        status_element = driver.find_element(By.CSS_SELECTOR, ".statuslabel-label")
        status_text = status_element.text.strip().lower()

        if "online" in status_text:
            bot_status = "✅ Сервер запущен!"
        elif "starting" in status_text:
            bot_status = "🟡 Сервер запускается (проверь через минуту)"
        else:
            bot_status = f"⚠️ Не удалось определить статус (текущее состояние: {status_text})"

        driver.quit()
        return bot_status

    except Exception as e:
        driver.quit()
        return f"❌ Ошибка: {e}"

# === ОБРАБОТКА КОМАНДЫ /server В ЛС И ГРУППЕ ===
@bot.message_handler(commands=['server'])
def handle_server(message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "🔄 Подключаюсь к Aternos...")
    result = start_aternos()
    bot.send_message(chat_id, result)

# === ЗАПУСК БОТА ===
bot.polling(none_stop=True)