from aiogram import Router, types
from aiogram.filters import Command
from database.db_handler import DatabaseHandler
from keyboards.main_menu import get_main_keyboard

# Создаем роутер для обработки сообщений
router = Router()
# Создаем экземпляр класса для работы с базой данных
db = DatabaseHandler()


@router.message(Command("start"))
async def cmd_start(message: types.Message):
    """
    Обработчик команды /start.
    Приветствует пользователя и показывает доступные команды.
    """
    welcome_text = """
    🤖 Добро пожаловать в бот для управления задачами!

    Доступные команды:
    /add - добавить новую задачу
    /list - показать все задачи
    /list_csv - скачать задачи в формате CSV

    Просто нажмите на кнопку ниже или введите команду!
    """

    # Отправляем приветственное сообщение с клавиатурой
    await message.answer(
        welcome_text,
        reply_markup=get_main_keyboard()
    )


@router.message(Command("add"))
async def cmd_add(message: types.Message):
    """
    Обработчик команды /add.
    Просит пользователя ввести текст задачи.
    """
    await message.answer(
        "📝 Введите текст задачи, которую хотите добавить:"
    )


@router.message(Command("list"))
async def cmd_list(message: types.Message):
    """
    Обработчик команды /list.
    Показывает все задачи из базы данных.
    """
    tasks = db.get_all_tasks()

    if not tasks:
        # Если задач нет
        await message.answer(
            "📭 Список задач пуст!",
            reply_markup=get_main_keyboard()
        )
        return

    # Формируем сообщение со списком задач
    tasks_text = "📋 Список всех задач:\n\n"

    for task in tasks:
        tasks_text += f"🆔 ID: {task[0]}\n"
        tasks_text += f"📝 Задача: {task[1]}\n"
        tasks_text += f"👤 Автор: {task[2]}\n"
        tasks_text += f"📅 Дата: {task[3]}\n"
        tasks_text += "─" * 30 + "\n"

    # Отправляем сообщение (Telegram ограничивает длину сообщений)
    if len(tasks_text) > 4096:
        # Если сообщение слишком длинное, разбиваем на части
        for i in range(0, len(tasks_text), 4096):
            part = tasks_text[i:i + 4096]
            # Для последней части добавляем клавиатуру
            if i + 4096 >= len(tasks_text):
                await message.answer(part, reply_markup=get_main_keyboard())
            else:
                await message.answer(part)
    else:
        await message.answer(tasks_text, reply_markup=get_main_keyboard())


@router.message(Command("list_csv"))
async def cmd_list_csv(message: types.Message):
    """
    Обработчик команды /list_csv.
    Отправляет CSV файл со всеми задачами.
    """
    csv_bytes = db.get_tasks_csv()

    # Проверяем, есть ли задачи (CSV с только заголовками весит около 50-60 байт)
    if len(csv_bytes) < 60:
        await message.answer(
            "📭 Нет задач для экспорта!",
            reply_markup=get_main_keyboard()
        )
        return

    # Создаем файл в памяти и отправляем его
    csv_file = types.BufferedInputFile(
        csv_bytes,
        filename="tasks.csv"  # Сохраняем как .csv по ТЗ
    )

    await message.answer_document(
        csv_file,
        caption="📊 CSV файл с задачами. Для правильного открытия в Excel выберите разделитель: точка с запятой (;)",
        reply_markup=get_main_keyboard()
    )


@router.message()
async def handle_text(message: types.Message):
    """
    Обработчик всех текстовых сообщений.
    Если пользователь отправил текст без команды, считаем это задачей.
    """
    # Проверяем, не является ли сообщение командой
    if message.text.startswith('/'):
        await message.answer(
            "❌ Неизвестная команда! Используйте кнопки меню.",
            reply_markup=get_main_keyboard()
        )
        return

    # Добавляем задачу в базу данных
    success = db.add_task(message.text, message.from_user.full_name)

    if success:
        await message.answer(
            "✅ Задача успешно добавлена!",
            reply_markup=get_main_keyboard()
        )
    else:
        await message.answer(
            "❌ Ошибка при добавлении задачи!",
            reply_markup=get_main_keyboard()
        )
