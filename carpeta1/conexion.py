import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        port='3306',
        user='root',
        password='1234',
        db='inicio_secion_ia'
    )
    if connection.is_connected():
        print("Conexion establecida")
except Error as ex:
    print("Eror durante la conexion: {}",format(ex))
finally:
    if connection.is_connected():
        connection.close()
        print("Conexion a la base de datos cerrada")