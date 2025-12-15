import tkinter as tk
from tkinter import messagebox
import sqlite3

class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Учет литературы в библиотеке")
        self.root.geometry("800x600")
        
        # Создание базы данных SQLite (если она еще не существует)
        self.conn = sqlite3.connect("library.db")
        self.cursor = self.conn.cursor()
        self.create_table()
        
        # Создание интерфейса
        self.create_widgets()

    def create_table(self):
        """Создание таблицы для хранения информации о книгах (если она еще не существует)."""
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                author TEXT,
                year INTEGER,
                genre TEXT
            )
        """)
        self.conn.commit()

    def create_widgets(self):
        """Создание элементов интерфейса."""
        # Ввод данных о книге
        self.title_label = tk.Label(self.root, text="Название книги:")
        self.title_label.pack(pady=5)
        self.title_entry = tk.Entry(self.root, width=50)
        self.title_entry.pack(pady=5)

        self.author_label = tk.Label(self.root, text="Автор книги:")
        self.author_label.pack(pady=5)
        self.author_entry = tk.Entry(self.root, width=50)
        self.author_entry.pack(pady=5)

        self.year_label = tk.Label(self.root, text="Год издания:")
        self.year_label.pack(pady=5)
        self.year_entry = tk.Entry(self.root, width=50)
        self.year_entry.pack(pady=5)

        self.genre_label = tk.Label(self.root, text="Жанр книги:")
        self.genre_label.pack(pady=5)
        self.genre_entry = tk.Entry(self.root, width=50)
        self.genre_entry.pack(pady=5)

        # Кнопка для добавления книги
        self.add_button = tk.Button(self.root, text="Добавить книгу", command=self.add_book)
        self.add_button.pack(pady=10)

        # Кнопка для обновления списка книг
        self.update_button = tk.Button(self.root, text="Обновить список книг", command=self.update_book_list)
        self.update_button.pack(pady=5)

        # Кнопка для удаления книги
        self.delete_button = tk.Button(self.root, text="Удалить книгу", command=self.delete_book)
        self.delete_button.pack(pady=5)

        # Кнопка для поиска книги
        self.search_button = tk.Button(self.root, text="Поиск книги", command=self.search_book)
        self.search_button.pack(pady=5)

        # Место для вывода списка книг
        self.book_listbox = tk.Listbox(self.root, width=80, height=15)
        self.book_listbox.pack(pady=10)

    def add_book(self):
        """Добавление книги в базу данных."""
        title = self.title_entry.get()
        author = self.author_entry.get()
        year = self.year_entry.get()
        genre = self.genre_entry.get()

        if not title or not author or not year or not genre:
            messagebox.showwarning("Ошибка", "Все поля должны быть заполнены.")
            return

        try:
            year = int(year)  # Проверка, что год — число
        except ValueError:
            messagebox.showwarning("Ошибка", "Год издания должен быть числом.")
            return
        
        # Добавляем книгу в базу данных
        self.cursor.execute("INSERT INTO books (title, author, year, genre) VALUES (?, ?, ?, ?)", 
                            (title, author, year, genre))
        self.conn.commit()

        messagebox.showinfo("Успех", "Книга успешно добавлена!")
        self.update_book_list()

        # Очищаем поля ввода
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)

    def update_book_list(self):
        """Обновление списка всех книг в базе данных."""
        self.book_listbox.delete(0, tk.END)  # Очищаем текущий список
        self.cursor.execute("SELECT id, title, author, year, genre FROM books")
        books = self.cursor.fetchall()
        
        for book in books:
            self.book_listbox.insert(tk.END, f"{book[0]} - {book[1]} ({book[2]}) - {book[3]}")

    def delete_book(self):
        """Удаление книги из базы данных."""
        selected = self.book_listbox.curselection()
        if not selected:
            messagebox.showwarning("Ошибка", "Выберите книгу для удаления.")
            return

        book_id = self.book_listbox.get(selected[0]).split(" - ")[0]
        self.cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
        self.conn.commit()

        messagebox.showinfo("Успех", "Книга удалена из базы данных.")
        self.update_book_list()

    def search_book(self):
        """Поиск книги по названию или автору."""
        search_term = self.title_entry.get().lower()

        if not search_term:
            messagebox.showwarning("Ошибка", "Введите название или автора для поиска.")
            return

        self.book_listbox.delete(0, tk.END)
        self.cursor.execute("SELECT id, title, author, year, genre FROM books WHERE title LIKE ? OR author LIKE ?", 
                            ('%' + search_term + '%', '%' + search_term + '%'))
        books = self.cursor.fetchall()

        for book in books:
            self.book_listbox.insert(tk.END, f"{book[0]} - {book[1]} ({book[2]}) - {book[3]}")

# Создание основного окна
root = tk.Tk()
app = LibraryApp(root)

# Запуск приложения
root.mainloop()
