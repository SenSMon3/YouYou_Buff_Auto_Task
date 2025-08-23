from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


class SQLAlchemyDBManager:
    def __init__(self, db_url):
        # 创建数据库引擎
        self.engine = create_engine(db_url)
        # 创建基类
        self.Base = declarative_base()
        # 创建会话工厂
        self.Session = sessionmaker(bind=self.engine)

    def create_table(self, model):
        """
        创建指定模型对应的数据库表
        :param model: 模型类
        """
        self.Base.metadata.create_all(self.engine, [model.__table__])

    def add_record(self, model, **kwargs):
        """
        向指定模型对应的表中添加一条记录
        :param model: 模型类
        :param kwargs: 记录的字段和值
        :return: 添加的记录对象
        """
        session = self.Session()
        try:
            record = model(**kwargs)
            session.add(record)
            session.commit()
            return record
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def get_record(self, model, **filters):
        """
        根据条件查询指定模型对应的表中的一条记录
        :param model: 模型类
        :param filters: 查询条件
        :return: 查询到的记录对象，若未找到则返回 None
        """
        session = self.Session()
        try:
            record = session.query(model).filter_by(**filters).first()
            return record
        except Exception as e:
            raise e
        finally:
            session.close()

    def get_records(self, model, **filters):
        """
        根据条件查询指定模型对应的表中的所有记录
        :param model: 模型类
        :param filters: 查询条件
        :return: 查询到的记录列表
        """
        session = self.Session()
        try:
            records = session.query(model).filter_by(**filters).all()
            return records
        except Exception as e:
            raise e
        finally:
            session.close()

    def update_record(self, model, filters, **updates):
        """
        根据条件更新指定模型对应的表中的记录
        :param model: 模型类
        :param filters: 查询条件
        :param updates: 要更新的字段和值
        :return: 更新的记录数量
        """
        session = self.Session()
        try:
            rows_updated = session.query(model).filter_by(**filters).update(updates)
            session.commit()
            return rows_updated
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def delete_record(self, model, **filters):
        """
        根据条件删除指定模型对应的表中的记录
        :param model: 模型类
        :param filters: 查询条件
        :return: 删除的记录数量
        """
        session = self.Session()
        try:
            rows_deleted = session.query(model).filter_by(**filters).delete()
            session.commit()
            return rows_deleted
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()