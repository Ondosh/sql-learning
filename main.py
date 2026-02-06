from datetime import datetime
import sqlite3

connection = sqlite3.connect('bd.db')
cursor = connection.cursor()

# Вариант А: Пользователь вводит в определенном формате
user_input = input(f"Input date of your expense (YYYY-MM-DD) (Tap enter for today date):  ")  # "2024-03-15"

if user_input == '':
    # Вариант Б: Текущая дата автоматически
    user_input = datetime.now().strftime("%Y-%m-%d")  # "2024-03-15"
user_category = input('Category: ')
user_amount = input('Amount: ')
user_description = input('Description of your expense (can be empty): ')
cursor.execute("""
    INSERT INTO expenses (date, category, amount, description)
    VALUES (?, ?, ?, ?)
""", (user_input, user_category, user_amount, user_description))
connection.commit()
connection.close()
print('GET OUT')