pip install psycopg2-binary

import psycopg2
from psycopg2 import Error

connection = None
cursor = None

try:
    # Подключение к существующей базе данных
    connection = psycopg2.connect(user="mgpu_ico_st_07",      # Замените на ваши данные
                                  password="RQf3QIaw",  # Замените на ваши данные
                                  host="95.131.149.21",        # Замените на ваши данные
                                  port="5432",        # Обычно 5432
                                  database="bi_sgl_data_student")     # Замените на ваши данные

    # Создание курсора для выполнения операций с базой данных
    cursor = connection.cursor()

    # Вывод информации о сервере PostgreSQL
    print("Информация о сервере PostgreSQL")
    print(connection.get_dsn_parameters(), "\n")

    # Выполнение SQL-запроса для получения версии
    cursor.execute("SELECT version();")
    # Получение результата
    record = cursor.fetchone()
    print("Вы подключены к - ", record, "\n")

except (Exception, Error) as error:
    print("Ошибка при подключении к PostgreSQL:", error)

finally:
    # Закрытие соединения (если оно было установлено)
    if connection:
        if cursor:
            cursor.close()
        connection.close()
        print("Соединение с PostgreSQL закрыто")