import asyncio
import logging
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from handlers.user_handlers import router

# Загружаем переменные окружения из файла .env
load_dotenv()

# Настройка логирования для отслеживания работы бота
logging.basicConfig(level=logging.INFO)

# Получаем токен бота из переменных окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")


async def main():
    """
    Основная функция запуска бота.
    """
    # Проверяем, что токен был загружен
    if not BOT_TOKEN:
        print("❌ Ошибка: BOT_TOKEN не найден в файле .env")
        print("📝 Пожалуйста, создайте файл .env и добавьте в него:")
        print("BOT_TOKEN=ваш_токен_бота")
        return

    # Создаем экземпляр бота и диспетчера
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Регистрируем роутеры (обработчики сообщений)
    dp.include_router(router)

    # Запускаем бота
    print("🤖 Бот запущен!")
    try:
        await dp.start_polling(bot)
    except Exception as e:
        print(f"❌ Ошибка при запуске бота: {e}")
    finally:
        # Корректно закрываем бота при остановке
        await bot.session.close()


if __name__ == "__main__":
    # Запускаем основную функцию
    asyncio.run(main())
