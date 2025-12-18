
from application.salary import calculate_salary
from application.db.people import get_employees

# Импорт модуля для работы с датой и временем
from datetime import datetime


from tqdm import tqdm
import time

if __name__ == '__main__':
    # Вывод текущей даты
    print(f'Текущая дата: {datetime.now().date()}')

    # Вызов импортированных функций
    calculate_salary()
    get_employees()

    # Демонстрация работы tqdm
    print('\nДемонстрация прогресс-бара tqdm:')
    for i in tqdm(range(10)):
        time.sleep(0.1)  # Имитация долгой задачи.

    print('Завершение программы.')