# 示例用法
from datetime import datetime, timedelta
import pandas as pd
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, VARCHAR, Float, TEXT

from sql_tool.SQLAlchemyDBManager import SQLAlchemyDBManager
# 创建数据库管理器实例
db_manager = SQLAlchemyDBManager('mysql+pymysql://root:root@localhost:3306/youyou')


class baseInfo(db_manager.Base):
    __tablename__ = 'baseInfo'
    id = Column(Integer,primary_key=True)
    token =Column(TEXT,nullable=False)
    taskTime = Column(Integer)

class UserModel(BaseModel):
    token: str
    taskTime: int

class siteGoods(db_manager.Base):
    __tablename__ = 'siteGoods'
    id = Column(Integer,primary_key=True)
    gameId = Column(VARCHAR(100),nullable=False)
    listSortType = Column(VARCHAR(100),nullable=False)
    listType = Column(VARCHAR(100),nullable=False)
    paintSeed = Column(VARCHAR(100),nullable=False)
    sortType = Column(VARCHAR(100),nullable=False)
    templateId = Column(VARCHAR(100),nullable=False)
    abrade = Column(Float,nullable=False)
    remark = Column(TEXT)

class SiteGoodsModel(BaseModel):
    gameId: str
    listSortType: str
    listType: str
    paintSeed: str
    sortType: str
    templateId: str
    abrade: float
    remark: str | None = None

# 创建表
db_manager.create_table(baseInfo)
db_manager.create_table(siteGoods)

def addBaseInfo(token,taskTime):
    db_manager.add_record(baseInfo,token=token,taskTime=taskTime)

def getBaseInfo():
    data = db_manager.get_record(baseInfo)
    return data
def updateBaseInfo(id,token,taskTime):
    db_manager.update_record(baseInfo,{'id':id},token=token,taskTime=taskTime)

def deleteBaseInfo(id):
    db_manager.delete_record(baseInfo,id=id)


def addSiteGoods(gameId,listSortType,listType,paintSeed,sortType,templateId,abrade,remark):
    db_manager.add_record(siteGoods,gameId=gameId,listSortType=listSortType,listType=listType,paintSeed=paintSeed,
                          sortType=sortType, templateId=templateId,abrade=abrade,remark=remark)

def getSiteGoods():
    return db_manager.get_records(siteGoods)

def updateSiteGoods(id,gameId,listSortType,listType,paintSeed,sortType,templateId,abrade,remark):
    db_manager.update_record(siteGoods,{'id':id},gameId=gameId,listSortType=listSortType,listType=listType,paintSeed=paintSeed,
                             sortType=sortType, templateId=templateId,abrade=abrade,remark=remark)

def deleteSiteGoods(id):
    db_manager.delete_record(siteGoods,id=id)

if __name__ == '__main__':
    print("")
    # addBaseInfo("2131",10)
    # updateBaseInfo(id=1,token=111,taskTime=20)
    # deleteBaseInfo(id=3)
    # baseInfo = getBaseInfo()
    # if baseInfo:
    #    print(baseInfo.token)
    # addSiteGoods(gameId=111,listSortType=111,listType=222,paintSeed=31321,sortType=32131,templateId=313,abrade=321,remark='fdafafadfas')
    # updateSiteGoods(id=1,gameId=2222,listSortType=111,listType=222,paintSeed=31321,sortType=32131,templateId=313,abrade=321,remark='fdafafadfas')
    # deleteSiteGoods(id=1)
    # print(len(getSiteGoods()))
