import pymysql
# from app.config.settings import DB_SERVER, DB_NAME


def get_connection():
    conn = pymysql.connect( host="localhost",
    user="root",
    password="1234",
    database="test",
    port=3306,
    )
    return conn
