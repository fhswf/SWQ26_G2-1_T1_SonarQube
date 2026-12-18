import os
from mysql.connector import connection

password = os.getenv('DB_PASSWORD')
connection.MySQLConnection(host='localhost', user='sonarsource', password=password)


class MyClass(object):
    def __init__(self):
        self.message = 'Hello'



def myfunc(param):
    if param is not None:
        print(param.test())


#adding something for commit
