"""
Fonin Workshop — Telegram-бот для автоматизации коммуникации
Отвечает на частые вопросы о нардах, доставке, гарантии и NFC
"""

import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Токен бота (получите у @BotFather)
BOT_TOKEN = "123456789:ABCdefGHIjklMNOpqrsTUVwxyz"

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Ответы на частые вопросы
ANSWERS = {
    "заказать": (
        "📦 <b>Как заказать нарды:</b>\n\n"
        "1. Напишите мне в личные сообщения или в Telegram-канал @foninworkshop\n"
        "2. Укажите желаемый материал и размер\n"
        "3. Мы согласуем сроки изготовления (обычно 7–14 дней)\n"
        "4. После подтверждения мы выставим счёт\n"
        "5. Изготовление и отправка с цифровым паспортом NFC\n\n"
        "💬 Напишите 'Привет' для начала диалога"
    ),
    "гарантия": (
        "🛡️ <b>Гарантия на изделие:</b>\n\n"
        "Мы даём гарантию 12 месяцев на все наши нарды.\n\n"
        "• Защита от производственных дефектов\n"
        "• Бесплатный ремонт при повреждении в процессе изготовления\n"
        "• Консультация по уходу за доской\n\n"
        "Каждая доска имеет уникальный цифровой паспорт для верификации."
    ),
    "nfc": (
        "📱 <b>Как работает NFC-верификация:</b>\n\n"
        "На обратной стороне доски установлен NFC-чип (NTAG215).\n\n"
        "1. Поднесите телефон к чипу\n"
        "2. Откроется страница с информацией о вашем цифровом паспорте\n"
        "3. Вы увидите уникальный идентификатор и историю изделия\n\n"
        "Работает на любом смартфоне с NFC (Android/iOS).\n"
        "Установка кошелька или приложений не требуется."
    ),
    "мастерская": (
        "📍 <b>Наша мастерская:</b>\n\n"
        "Fonin Workshop находится в Омске.\n\n"
        "Мы используем CNC-станок для точной обработки древесины,\n"
        "ручную шлифовку и финальную отделку.\n\n"
        "💬 Для записи на визит напишите в Telegram"
    ),
    "приехать": (
        "🚗 <b>Визит в мастерскую:</b>\n\n"
        "Да, вы можете приехать посмотреть процесс создания и выбрать материалы!\n\n"
        "• Посмотреть CNC-станок в работе\n"
        "• Выбрать породу дерева\n"
        "• Увидеть готовые образцы\n\n"
        "📍 Напишите для согласования времени: @foninworkshop"
    ),
}


@dp.message(Command("start"))
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    welcome_text = (
        "👋 Добро пожаловать в <b>Fonin Workshop</b>!\n\n"
        "Я помогу ответить на ваши вопросы о премиальных нардах ручной работы.\n\n"
        "Задайте вопрос или выберите тему:\n\n"
        "• Как заказать?\n"
        "• Есть ли гарантия?\n"
        "• Как работает NFC?\n"
        "• Где мастерская?\n"
        "• Можно ли приехать?"
    )
    await message.answer(welcome_text, parse_mode="HTML")


@dp.message(Command("help"))
async def cmd_help(message: Message):
    """Обработчик команды /help"""
    help_text = (
        "📋 <b>Доступные команды:</b>\n\n"
        "/start — начало работы\n"
        "/help — эта справка\n\n"
        "Вы также можете задать вопрос текстом — я постараюсь понять его и помочь."
    )
    await message.answer(help_text, parse_mode="HTML")


@dp.message()
async def handle_message(message: Message):
    """Обработчик всех текстовых сообщений"""
    text = message.text.lower().strip()

    # Поиск ключевых слов в сообщении
    for keyword, answer in ANSWERS.items():
        if keyword in text:
            await message.answer(answer, parse_mode="HTML")
            return

    # Если ничего не найдено
    default_answer = (
        "🤔 Я могу ответить на вопросы о:\n\n"
        "• Заказе нардов\n"
        "• Гарантии\n"
        "• NFC-верификации\n"
        "• Нашей мастерской\n"
        "• Визите к нам\n\n"
        "Задайте вопрос более конкретно, пожалуйста."
    )
    await message.answer(default_answer, parse_mode="HTML")


async def main():
    """Главная функция для запуска бота"""
    logger.info("Запуск бота Fonin Workshop...")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    print("⚠️  ВАЖНО: Укажите BOT_TOKEN в файле bot.py")
    print("Получите токен у @BotFather в Telegram\n")
    print("После настройки запустите: python bot.py")
    
    # Раскомментируйте для запуска:
    # asyncio.run(main())

