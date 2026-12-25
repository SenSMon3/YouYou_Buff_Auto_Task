from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Column, Integer, VARCHAR, Float, TEXT
from sqlalchemy.orm import deferred

from sql_tool.SQLAlchemyDBManager import SQLAlchemyDBManager
from youyou_config import database_url

db_manager = SQLAlchemyDBManager(database_url())


class baseInfo(db_manager.Base):
    __tablename__ = "baseInfo"
    id = Column(Integer, primary_key=True)
    # Old databases require a non-null column. Never fetch the legacy value.
    token = deferred(Column(TEXT, nullable=False, default=""))
    taskTime = Column(Integer)


class UserModel(BaseModel):
    model_config = ConfigDict(extra="forbid")
    taskTime: int = Field(strict=True, ge=1)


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


def init_tables():
    db_manager.create_table(baseInfo)
    db_manager.create_table(siteGoods)


def getBaseInfo():
    return db_manager.get_record(baseInfo)


def interval_minutes():
    row = getBaseInfo()
    return row.taskTime if row and row.taskTime and row.taskTime > 0 else 10


def save_interval(minutes):
    row = getBaseInfo()
    if row is None:
        db_manager.add_record(baseInfo, taskTime=minutes)
    else:
        db_manager.update_record(baseInfo, {"id": row.id}, taskTime=minutes)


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
