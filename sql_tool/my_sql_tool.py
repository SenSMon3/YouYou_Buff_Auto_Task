import pymysql


class MySQLTool:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        self.connection = pymysql.connect(host=self.host, user=self.user, password=self.password,
                                          database=self.database,
                                          autocommit=True  # 设置自动提交，避免事务锁定
                                          )

    def reconnect(self):
        self.connection.ping(reconnect=True)

    def execute_query(self, query):
        try:
            if not self.connection:
                self.connect()
            else:
                self.reconnect()
            with self.connection.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                return result
        except pymysql.Error as e:
            print("Error executing query:", e)

    def execute_insert_update(self, query, data, isBegin: bool = True):
        try:
            if not self.connection:
                self.connect()
            else:
                self.reconnect()
            with self.connection.cursor() as cursor:
                cursor.execute(query, data)
                result = cursor.fetchall()
                return result
        except pymysql.Error as e:
            print("Error executing query:", e)

    def execute_insert_many(self, query, data, isBegin: bool = True):
        try:
            if not self.connection:
                self.connect()
            else:
                self.reconnect()
            with self.connection.cursor() as cursor:
                cursor.executemany(query, data)
                result = cursor.fetchall()
                return result
        except pymysql.Error as e:
            print("Error executing query:", e)

    def execute_many_insert_update(self, query, data, isBegin: bool = True):
        try:
            if not self.connection:
                self.connect()
            else:
                self.reconnect()
            with self.connection.cursor() as cursor:
                cursor.executemany(query, data)
                result = cursor.fetchall()
                return result
        except pymysql.Error as e:
            print("Error executing query:", e)

    def close(self):
        if self.connection:
            self.connection.close()
