"""Local settings and item list. The browser never needs an account token."""
from contextlib import asynccontextmanager

from fastapi import Body, FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from sql_tool.data_operation import (
    SiteGoodsModel, UserModel, addSiteGoods, deleteSiteGoods, interval_minutes,
    getSiteGoods, init_tables, save_interval,
)
from youyou_config import ConfigError, yy_token


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_tables()
    yield


app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.exception_handler(RequestValidationError)
async def invalid_request(request: Request, exc: RequestValidationError):
    # The old form sent a token. Do not echo it in FastAPI's validation details.
    if request.url.path == "/add/baseInfo":
        detail = "这里只接收检查间隔，请传入正整数分钟数。"
    else:
        detail = "请检查提交的字段和数据类型。"
    return JSONResponse(status_code=422, content={"detail": detail})


@app.post("/add/baseInfo")
def add_base_info(item: UserModel):
    save_interval(item.taskTime)
    return {"code": 200, "msg": "已保存"}


@app.get("/get/baseInfo")
def get_base_info():
    try:
        yy_token()
        configured = True
    except ConfigError:
        configured = False
    return {
        "code": 200, "msg": "成功",
        "data": {
            "taskTime": interval_minutes(),
            "tokenConfigured": configured,
        },
    }


@app.post("/add/site/goods")
def add_site_goods(item: SiteGoodsModel):
    addSiteGoods(**item.model_dump())
    return {"code": 200, "msg": "成功"}


@app.get("/get/site/goods")
def get_site_goods():
    return {"code": 200, "msg": "成功", "data": getSiteGoods()}


@app.post("/delete/site/goods")
def delete_site_goods(id: int = Body()):
    deleteSiteGoods(id=id)
    return {"code": 200, "msg": "成功"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001, access_log=False)
