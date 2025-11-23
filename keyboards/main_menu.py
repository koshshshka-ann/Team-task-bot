from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_keyboard():
    """
    Создание основной клавиатуры с командами.

    Returns:
        ReplyKeyboardMarkup: клавиатура с кнопками команд
    """
    # Создаем кнопки для основных команд
    buttons = [
        [KeyboardButton(text="/add")],
        [KeyboardButton(text="/list")],
        [KeyboardButton(text="/list_csv")]
    ]

    # Создаем клавиатуру с кнопками
    keyboard = ReplyKeyboardMarkup(
        keyboard=buttons,  # Теперь передаем keyboard с кнопками
        resize_keyboard=True,  # Клавиатура подстраивается под размер экрана
        one_time_keyboard=False  # Клавиатура не скрывается после использования
    )

    return keyboard
