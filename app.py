# app.py
from flask import Flask
import threading
import os
import bot  # ← импортируем твой основной код

app = Flask(__name__)

@app.route('/')
def index():
    return "Бот Учалинского колледжа работает!"

@app.route('/health')
def health():
    return "OK", 200

# Запускаем бота в фоновом потоке
def run_bot():
    # Здесь вызываем твой основной цикл из bot.py
    # Но проще запустить его через threading прямо в bot.py
    pass

if __name__ == '__main__':
    # Запускаем бота в потоке
    bot_thread = threading.Thread(target=bot.run_bot, daemon=True)
    bot_thread.start()
    
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)