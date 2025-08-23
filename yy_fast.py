
import uvicorn
from fastapi import FastAPI ,Request,Body
from starlette.middleware.cors import CORSMiddleware

from sql_tool.data_operation import getBaseInfo, baseInfo, updateBaseInfo, addBaseInfo, siteGoods, addSiteGoods, \
    getSiteGoods, deleteSiteGoods, UserModel, SiteGoodsModel
from yyAccount import yyAccount

app = FastAPI()

origins = [
    "http://localhost:3000",  # 允许的源，可以根据实际情况添加更多
    "http://111.229.157.105:666"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/add/baseInfo")
async def add_base_info(item:UserModel):
    isNormal = isTokenNormal(item.token)
    if isNormal:
        data =getBaseInfo()
        if data:
            updateBaseInfo(id=data.id,token=item.token,taskTime=item.taskTime)
        else:
            addBaseInfo(token=item.token,taskTime=item.taskTime)
        return {'code':200,'msg':"成功"}
    else:
        return {'code':201,'msg':"token不正确"}


@app.get("/get/baseInfo")
async def get_base_info():
     data =getBaseInfo()
     if data:
         isNormal = isTokenNormal(data.token)
         return {'code':200,'msg':"成功",'data':{'token':data.token,'taskTime':data.taskTime,'isTokenNormal':isNormal}}
     else:
         return {'code':200,'msg':"成功",'data':{'token':"",'taskTime':"",'isTokenNormal':False}}

def isTokenNormal(token):
    """
    判断token是否正常
    :param token:
    :return:
    """
    buffAccount= yyAccount(token=token)
    return buffAccount.isTokenOk()


@app.post("/add/site/goods")
async def add_sie_goods(item:SiteGoodsModel):
    addSiteGoods(gameId=item.gameId,listSortType=item.listSortType,listType=item.listType,paintSeed=item.paintSeed,
                 sortType=item.sortType,templateId=item.templateId,abrade=item.abrade,remark=item.remark)
    return {'code':200,'msg':"成功"}

@app.get("/get/site/goods")
async def get_sie_goods():
    data = getSiteGoods()
    return {'code':200,'msg':"成功",'data':data}

@app.post("/delete/site/goods")
async def delete_site_goods(id:int=Body()):
    deleteSiteGoods(id=id)
    return {'code':200,'msg':"成功"}


if __name__ == '__main__':
    print("aa")
    #runTask()
    isTokenNormal("eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJqdGkiOiIyZTcwNjAzZDVkZmY0MWM3YTZkY2Q0MjNlZGRhMTZmNyIsIm5hbWVpZCI6Ijc2MTgxOTMiLCJJZCI6Ijc2MTgxOTMiLCJ1bmlxdWVfbmFtZSI6IllQMDAwNzYxODE5MyIsIk5hbWUiOiJZUDAwMDc2MTgxOTMiLCJ2ZXJzaW9uIjoiaVBlIiwibmJmIjoxNzQwNDkyMTI2LCJleHAiOjE3NDEzNTYxMjYsImlzcyI6InlvdXBpbjg5OC5jb20iLCJkZXZpY2VJZCI6ImNiZmM0ZDJjLTNkYTMtNGJhNi1hN2U2LTg0N2M2MjFmNDBlNiIsImF1ZCI6InVzZXIifQ.TKVTpwTXYjxzVpiYdPP7woxuHnlJb0pOiZ-MBOo-pps")

    #uvicorn.run("yy_fast:app", reload=False,port=8001)
    #start by uvicorn yy_fast:app --port 8001
    #运行后端API于8001



