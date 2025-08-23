import pymysql
from dbutils.pooled_db import PooledDB


class MySqlToolPool:
    def __init__(self, host, user, password, database, port=3306, max_connections=100):
        self.pool = PooledDB(
            creator=pymysql,
            maxconnections=max_connections,
            mincached=2,
            maxcached=100,
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
            charset='utf8mb4',
            autocommit=True
        )

    def get_connection(self):
        try:
            return self.pool.connection()
        except Exception as e:
            print(f"连接数据库失败: {e}")
            raise

    def execute(self, sql, params=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(sql, params)
            conn.commit()
            return cursor.lastrowid
        except Exception as e:
            print(f"执行SQL失败: {e}")
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    def executemany(self, sql, params=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.executemany(sql, params)
            conn.commit()
            return cursor.lastrowid
        except Exception as e:
            print(f"执行SQL失败: {e} {params}")
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    def fetch_all(self, sql, params=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(sql, params)
            return cursor.fetchall()
        except Exception as e:
            print(f"查询失败: {e}")
            raise
        finally:
            cursor.close()
            conn.close()

    def fetch_one(self, sql, params=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(sql, params)
            return cursor.fetchone()
        except Exception as e:
            print(f"查询失败: {e}")
            raise
        finally:
            cursor.close()
            conn.close()

    def update(self, sql, params=None):
        return self.execute(sql, params)

    def delete(self, sql, params=None):
        return self.execute(sql, params)

    def create_table(self,sql):
        return self.execute(sql)




