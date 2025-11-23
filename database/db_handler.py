import sqlite3
import datetime
import csv
import io
from typing import List, Tuple


class DatabaseHandler:
    """
    Класс для работы с базой данных SQLite.
    Отвечает за создание таблиц и операции с задачами.
    """

    def __init__(self, db_name: str = "tasks.db"):
        """
        Инициализация подключения к базе данных.

        Args:
            db_name (str): имя файла базы данных
        """
        self.db_name = db_name
        self.init_db()

    def init_db(self):
        """Создание таблицы tasks, если она не существует."""
        # Подключаемся к базе данных
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        # Создаем таблицу для хранения задач
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                user TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')

        # Сохраняем изменения и закрываем соединение
        conn.commit()
        conn.close()

    def add_task(self, text: str, user: str) -> bool:
        """
        Добавление новой задачи в базу данных.

        Args:
            text (str): текст задачи
            user (str): имя пользователя

        Returns:
            bool: True если успешно, False если ошибка
        """
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()

            # Получаем текущее время
            current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Вставляем новую задачу
            cursor.execute(
                "INSERT INTO tasks (text, user, created_at) VALUES (?, ?, ?)",
                (text, user, current_time)
            )

            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Ошибка при добавлении задачи: {e}")
            return False

    def get_all_tasks(self) -> List[Tuple]:
        """
        Получение всех задач из базы данных.

        Returns:
            List[Tuple]: список всех задач
        """
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()

            # Получаем все задачи, отсортированные по дате создания
            cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
            tasks = cursor.fetchall()

            conn.close()
            return tasks
        except Exception as e:
            print(f"Ошибка при получении задач: {e}")
            return []

    def get_tasks_csv(self) -> bytes:
        """
        Формирование CSV файла со всеми задачами.
        Использует точку с запятой как разделитель для корректного отображения в Excel.

        Returns:
            bytes: CSV файл в кодировке utf-8-sig
        """
        tasks = self.get_all_tasks()

        if not tasks:
            return "".encode('utf-8-sig')

        # Создаем строковый буфер для CSV
        output = io.StringIO()

        # Создаем writer с точкой с запятой как разделителем
        writer = csv.writer(output, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)

        # Записываем заголовки на русском
        writer.writerow(['ID', 'Задача', 'Пользователь', 'Дата создания'])

        # Записываем данные
        for task in tasks:
            writer.writerow([task[0], task[1], task[2], task[3]])

        # Получаем строку и кодируем в utf-8-sig (с BOM для Excel)
        csv_content = output.getvalue()
        output.close()

        return csv_content.encode('utf-8-sig')
