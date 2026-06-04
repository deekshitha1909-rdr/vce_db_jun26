import pymysql
import db_connect2 as db2

def create_db():
    query = 'create database if not exists deeks_db'
    try:
        connection = db2.db_connect()
        cursor = connection.cursor()
        result = cursor.execute(query)
        connection.commit()
        cursor.close()
        #connection.close()
        db2.db_disconnect(connection)
        if result == 1:
            print('DB created')
        else:
            print('DB already exist')

    except Exception as e:
        print('DB creation failed', e)

def create_table():
    query = 'create table if not exists employees(emp_id int primary key auto_increment, emp_name varchar(50) not null, designation varchar(50) not null, salary float, phone_number bigint not null unique)'
    try:
        connection = db2.db_connect()
        cursor = connection.cursor()
        result = cursor.execute(query)
        connection.commit()
        cursor.close()
        #connection.close()
        db2.db_disconnect(connection)
        if result == 1:
            print('Table created')
        else:
            print('Table already exists')

    except Exception as e:
        print('Table creation failed', e)

create_db()
create_table()