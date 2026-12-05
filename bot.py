import os
import platform
import psutil
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
DEVICE_NAME = os.getenv('DEVICE_NAME', platform.node())


def get_system_info():
    """Собирает информацию о системе"""
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    
    # Редкоиспользуемые параметры
    processes = len(psutil.pids())
    users = len(psutil.users())
    
    net = psutil.net_io_counters()
    net_sent = net.bytes_sent / (1024**2)  # в МБ
    net_recv = net.bytes_recv / (1024**2)  # в МБ
    
    return f"""
📊 [{DEVICE_NAME}] Системный отчёт

💻 Система:
OS: {platform.system()}
CPU: {cpu}%
RAM: {memory.percent}%
Диск: {disk.percent}%

🔧 Дополнительно:
Процессов: {processes}
Пользователей: {users}
Сеть отправлено: {net_sent:.1f} МБ
Сеть получено: {net_recv:.1f} МБ
"""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /start"""
    await update.message.reply_text(
        f"Привет! Я бот для мониторинга [{DEVICE_NAME}]\n\n"
        "Доступные команды:\n"
        "/status - Отчёт о системе\n"
        "/time - Текущее время на компьютере"
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /status"""
    await update.message.reply_text(get_system_info())


async def time_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /time"""
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    await update.message.reply_text(f"🕐 [{DEVICE_NAME}] Время: {current_time}")


def main():
    """Запуск бота"""
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("time", time_command))
    app.run_polling()


if __name__ == '__main__':
    main()
