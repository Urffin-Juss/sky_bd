# Исходные данные для заполнения таблиц
import csv


cur.execute("SET search_path TO student_schema_name;")

with open('customers_data.csv', newline='') as file:
    customers_data = [row for row in csv.reader(file) if 'customer_id' not in row]

with open('employees_data.csv', newline='') as file:
    employees_data = [row for row in csv.reader(file) if 'first_name' not in row]

with open('orders_data.csv', newline='') as file:
    orders_data = [row for row in csv.reader(file) if 'order_id' not in row]

# Импортируйте библиотеку psycopg2
import psycopg2
# Создайте подключение к базе данных
conn = psycopg2.connect(
    host="sql_db",
    port="5432",
    dbname="analysis",
    user="simple",
    password="qweasd963"
)

# Открытие курсора
cur = conn.cursor()

# Не меняйте и не удаляйте эти строки - они нужны для проверки
cur.execute("create schema if not exists itresume17248;")
cur.execute("SET search_path TO itresume17248;")
cur.execute("DROP TABLE IF EXISTS orders")
cur.execute("DROP TABLE IF EXISTS customers")
cur.execute("DROP TABLE IF EXISTS employees")


# Ниже напишите код запросов для создания таблиц
cur.execute("""
CREATE TABLE itresume17248.customers (
    customer_id VARCHAR(5) PRIMARY KEY,
    company_name VARCHAR(100) NOT NULL,
    contact_name VARCHAR(100) NOT NULL
);
""")

cur.execute("""
CREATE TABLE itresume17248.employees (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(25) NOT NULL,
    last_name VARCHAR(35) NOT NULL,
    title VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    notes TEXT
);
""")

cur.execute("""
CREATE TABLE itresume17248.orders (
    order_id INT PRIMARY KEY,
    customer_id VARCHAR(5) NOT NULL REFERENCES itresume17248.customers(customer_id),
    employee_id INT NOT NULL REFERENCES itresume17248.employees(employee_id),
    order_date DATE NOT NULL,
    ship_city VARCHAR(100) NOT NULL
);
""")
# Зафиксируйте изменения в базе данных
conn.commit()

#Теперь приступаем к операциям вставок данных
# Запустите цикл по списку customers_data и выполните запрос формата
# INSERT INTO itresume3270.table (column1, column2, ...) VALUES (%s, %s, ...) returning ", data)
# В конце каждого INSERT-запроса обязательно должен быть оператор returning

for row in customers_data:
    cur.execute("""
        INSERT INTO itresume17248.customers (customer_id, company_name, contact_name)
        VALUES (%s, %s, %s)
        RETURNING *;
    """, row)



# Не меняйте и не удаляйте эти строки - они нужны для проверки
conn.commit()
res_customers = cur.fetchall()

# Запустите цикл по списку employees_data и выполните запрос формата
# INSERT INTO table (column1, column2, ...) VALUES (%s, %s, ...) returning *", data)
# В конце каждого INSERT-запроса обязательно должен быть оператор returning *
for row in employees_data:
    # если в CSV нет notes, добавим None
    if len(row) == 5:
        row.append(None)

    cur.execute("""
        INSERT INTO itresume17248.employees (employee_id, first_name, last_name, title, birth_date, notes)
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING *;
    """, row)

# Не меняйте и не удаляйте эти строки - они нужны для проверки
conn.commit()
res_employees = cur.fetchall()


# Запустите цикл по списку orders_data и выполните запрос формата
# INSERT INTO table (column1, column2, ...) VALUES (%s, %s, ...) returning *", data)
# В конце каждого INSERT-запроса обязательно должен быть оператор returning *
for row in orders_data:
    cur.execute("""
        INSERT INTO itresume17248.orders (order_id, customer_id, employee_id, order_date, ship_city)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING *;
    """, row)




# Не меняйте и не удаляйте эти строки - они нужны для проверки
conn.commit()
res_orders = cur.fetchall()

# Закрытие курсора
cur.close()

# Закрытие соединения
conn.close()