import copy
import random
import threading

import json
import time
from EmailOP import EmailOP
from sql_tool.data_operation import getBaseInfo, getSiteGoods
from yyAccount import yyAccount

sendEmail ="1749966395@qq.com"
# sendEmail ="360342388@qq.com"

def get_base_info():
    return getBaseInfo()

def get_site_goods():
    return getSiteGoods()

def runTask():

    baseInfo = get_base_info()
    if not baseInfo:
       return
    buff_account = yyAccount(token=baseInfo.token)

    if buff_account.isTokenOk():

        items = get_site_goods()
        sendDatas =[]
        for item in items:
            item =item.__dict__
            paintSeed = item['paintSeed']

            listPaintSeed= paintSeed.split("&")
            if len(listPaintSeed)>0:
                for i in range(len(listPaintSeed)):
                    random_int = random.randint(5, 10)
                    time.sleep(random_int)  # 延时5s

                    paintSeed = listPaintSeed[i]
                    goodsItems = buff_account.get_sell_order(item,paintSeed)
                    if goodsItems is None:
                        continue
                    for findItem in goodsItems:
                        abrade = findItem['abrade']
                        price = findItem['price']
                        if float(abrade) < item['abrade']:
                            # 发送邮件
                            deepcopyItem = copy.deepcopy(item)
                            deepcopyItem['sellPrice']=price
                            sendDatas.append(deepcopyItem)


            # goodsItems = buff_account.get_sell_order(item,paintSeed)
            # if goodsItems is None:
            #     continue
            # for findItem in goodsItems:
            #     abrade = findItem['abrade']
            #     if float(abrade) < item['abrade']:
            #         # 发送邮件
            #         sendDatas.append(item)
        if len(sendDatas)>=0:
            # 发送一封邮件
            sendDatasStr = "悠悠有品的模版数据:'\n'"
            for item in sendDatas:
                sendDatasStr += item['remark']+"- 售卖价格:"+item['sellPrice']+'\n'
            email = EmailOP(host="smtp.qq.com", port=465, user="360342388@qq.com", password="pdyspetztguccbda")
            email.send(From="360342388@qq.com", To=sendEmail, Subject="悠悠有品数据推送", Context=sendDatasStr, to_addrs=sendEmail)

    else:
        email = EmailOP(host="smtp.qq.com", port=465, user="360342388@qq.com", password="pdyspetztguccbda")
        email.send(From="360342388@qq.com", To=sendEmail, Subject="悠悠有品数据推送", Context="悠悠token过期，请重新设置", to_addrs=sendEmail)



# 定义定时任务的线程
def scheduled_task():

    while True:
        runTask()

        taskTime = 10
        baseInfo = get_base_info()
        if baseInfo:
            taskTime = baseInfo.taskTime

        time.sleep(taskTime*60)  # 等待5分钟


def initData():
    # 创建一个线程来运行调度任务
    scheduler_thread = threading.Thread(target=scheduled_task)
    scheduler_thread.start()




if __name__ == '__main__':
    print("aa")
    initData()
    # runTask()




