import pymysql
import db_connect2 as db2

def insert_row():
    query = """insert into employees(emp_name, designation, salary, phone_number) values('deekshu', 'DB Admin', 75000, 8876541210)"""
    try:
        connection = db2.db_connect()
        cursor = connection.cursor()
        result = cursor.execute(query)
        connection.commit()
        cursor.close()
        db2.db_disconnect(connection)
        if result == 1:
            print('Row inserted')
        else:
            print('Row insertion failed')
    except Exception as e:
        print("Error inserting row:", e)

insert_row()
