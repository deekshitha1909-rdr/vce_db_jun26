import pymysql

connection = pymysql.connect(user='root', password='deekshu@1909', port=3306, database='deeks_db',charset='UTF8',host='localhost')

print("Connection successful")
connection.close()
print("Disconnected successfully")