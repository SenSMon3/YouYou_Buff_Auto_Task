import threading
from dataclasses import dataclass, asdict

import json
import time
from datetime import datetime

import requests
import random
import copy

from fastapi import FastAPI ,Request
from fastapi.responses import HTMLResponse

from fastapi.templating import Jinja2Templates

app = FastAPI()


@dataclass
class ItemGoods:
      id:str
      name:str

@app.get("/read/goods")
async def read_goods():
    strGoodsIds = readGoodsIds()
    if strGoodsIds != '':
        oldItems = json.loads(strGoodsIds)
        return oldItems
    else:
        return []

@app.post("/write/goods")
async def write_goods(item:ItemGoods):
    writeSearchGoodsIds(item)
    return "成功"


@app.post("/delete/goods")
async def delete_goods(id:str):
    deleteSearchGoodsIds(id)
    return "成功"


@app.post("/write/cookie")
async def write_cookie(cookie_:str):
    writeCookie(cookie_)
    return "成功"


@app.get("/read/cookie")
async def read_cookie():
    return readCookie()






def writeCookie(cookie_:str):
    """
    写入cookie到本地
    :param cookie_:
    :return:
    """
    file = open("cookie.txt", "w")  # 打开文件，以写入模式
    file.write(cookie_)  # 写入内容
    file.close()  # 关闭文件

def readCookie()->str:
    """
    读cookie
    :return:
    """
    file = open("cookie.txt", "r", encoding='utf-8')  # 打开文件，以写入模式
    text = file.read()
    return text





def writeSearchGoodsIds(itemGoods:ItemGoods):
    """
    写入商品数据
    :param itemGoods:
    :return:
    """
    dict_goods =asdict(itemGoods)
    strGoodsIds = readGoodsIds()
    if strGoodsIds == '':
       #没有空的数据，直接写入
       list = []
       list.append(dict_goods)
       person_json = json.dumps(list, ensure_ascii=False)
       file = open("goodsIds.txt", "w")  # 打开文件，以写入模式
       file.write(person_json)
       file.close()
    else:
        oldItems = json.loads(strGoodsIds)
        for item in oldItems:
            if item['id'] == dict_goods['id']:
                oldItems.remove(item)

        oldItems.append(dict_goods)
        person_json = json.dumps(oldItems, ensure_ascii=False)
        file = open("goodsIds.txt", "w")  # 打开文件，以写入模式
        file.write(person_json)
        file.close()

def deleteSearchGoodsIds(id:str):
    """
    删除商品
    :param id:
    :return:
    """
    strGoodsIds = readGoodsIds()
    if strGoodsIds != '':
        oldItems = json.loads(strGoodsIds)
        for item in oldItems:
            if item['id'] == id:
                oldItems.remove(item)
        person_json = json.dumps(oldItems, ensure_ascii=False)
        file = open("goodsIds.txt", "w")  # 打开文件，以写入模式
        file.write(person_json)
        file.close()

def readGoodsIds()->str:
    """
    读商品数据
    :return:
    """
    file = open("goodsIds.txt", "r", encoding='utf-8')  # 打开文件，以写入模式
    text = file.read()
    return text

def get_ua():
    first_num = random.randint(55, 62)
    third_num = random.randint(0, 3200)
    fourth_num = random.randint(0, 140)
    os_type = [
        '(Windows NT 6.1; WOW64)', '(Windows NT 10.0; WOW64)', '(X11; Linux x86_64)',
        '(Macintosh; Intel Mac OS X 10_12_6)'
    ]
    chrome_version = 'Chrome/{}.0.{}.{}'.format(first_num, third_num, fourth_num)

    ua = ' '.join(['Mozilla/5.0', random.choice(os_type), 'AppleWebKit/537.36',
                   '(KHTML, like Gecko)', chrome_version, 'Safari/537.36']
                  )
    return ua

def get_random_header() -> dict:
    return {'User-Agent': get_ua()}

class BuffAccount:
    """
    支持自定义User-Agent
    参数为Buff的cookie
    参考格式：
    session=*******
    若报错，大概率是因为你被BUFF的反爬虫机制检测到了，请多次尝试！

    附：
    Buff的每个商品的每种磨损（品质）均有一个独立的goods_id,每一件商品都有一个独立的id
    """

    def __init__(self, buffcookie, user_agent=get_ua()):
        self.session = requests.session()
        self.session.headers = {'User-Agent': user_agent}
        headers = copy.deepcopy(self.session.headers)
        headers['Cookie'] = buffcookie
        try:
            self.username = json.loads(
                self.session.get('https://buff.163.com/account/api/user/info', headers=headers).text).get('data').get(
                'nickname')
        except :
            raise ValueError('Buff登录失败！请稍后再试或检查cookie填写是否正确.')

    def get_user_nickname(self) -> str:
        """
        :return: str
        """
        return self.username

    def get_user_brief_assest(self) -> dict:
        """
        包含用户余额等信息
        :return: dict
        """
        return json.loads(
            self.session.get('https://buff.163.com/api/asset/get_brief_asset').text).get('data')

    def search_goods(self, key: str, game_name='csgo') -> list:
        return json.loads(self.session.get('https://buff.163.com/api/market/search/suggest', params={
            'text': key,
            'game': game_name
        }).text).get('data').get('suggestions')

    def get_sell_order(self, goods_id, page_num=1, game_name='csgo', sort_by='default', proxy=None) -> dict:


        """
        https://buff.163.com/api/market/goods/sell_order?game=csgo&goods_id=968277&page_num=1&sort_by=default&mode=&allow_tradable_cooldown=1&paintseed=763&_=1732972535025
        获取指定饰品的在售商品
        :return: dict
        """
        params = {'game': game_name,
                  'goods_id': goods_id,
                  'page_num': page_num,
                  'sort_by': sort_by}
        if sort_by != 'default':
            return json.loads(self.session.get('https://buff.163.com/api/market/goods/sell_order', params=params,
                                               headers=get_random_header(), proxies=proxy).text).get('data')
        else:
            return json.loads(requests.get('https://buff.163.com/api/market/goods/sell_order', params=params,
                                           headers=get_random_header(), proxies=proxy).text).get('data')

    def get_sell_order_paintseed(self, goods_id, paintseed,page_num=1, game_name='csgo', sort_by='default',allow_tradable_cooldown='1',proxy=None) -> dict:

        """
        https://buff.163.com/api/market/goods/sell_order?game=csgo&goods_id=968277&page_num=1&sort_by=default&mode=&allow_tradable_cooldown=1&paintseed=763&_=1732972535025
        获取指定饰品的在售商品
        :return: dict
        """
        current_time_seconds = time.time()

        # 转换为毫秒
        current_time_milliseconds = int(current_time_seconds * 1000)
        params = {'game': game_name,
                  'goods_id': goods_id,
                  'page_num': page_num,
                  'sort_by': sort_by,
                  'allow_tradable_cooldown':allow_tradable_cooldown,
                  'paintseed':paintseed,
                  '_':current_time_milliseconds
                  }
        if sort_by != 'default':
            return json.loads(self.session.get('https://buff.163.com/api/market/goods/sell_order', params=params,
                                               headers=get_random_header(), proxies=proxy).text).get('data')
        else:
            return json.loads(requests.get('https://buff.163.com/api/market/goods/sell_order', params=params,
                                           headers=get_random_header(), proxies=proxy).text).get('data')


    def get_available_payment_methods(self, sell_order_id, goods_id, price, game_name='csgo') -> dict:
        """
        :param game_name:默认为csgo
        :param sell_order_id:
        :param goods_id:
        :param price:饰品价格
        :return: dict key只会包含buff-alipay和buff-bankcard，若不存在key，则代表此支付方式不可用。value值为当前余额
        """

        methods = json.loads(self.session.get('https://buff.163.com/api/market/goods/buy/preview', params={
            'game': game_name,
            'sell_order_id': sell_order_id,
            'goods_id': goods_id,
            'price': price
        }).text).get('data').get('pay_methods')
        available_methods = dict()
        if methods[0].get('error') is None:
            available_methods['buff-alipay'] = methods[0].get('balance')
        if methods[2].get('error') is None:
            available_methods['buff-bankcard'] = methods[2].get('balance')
        return available_methods

    def buy_goods(self, sell_order_id, goods_id, price, pay_method: str, ask_seller_send_offer: bool,
                  game_name='csgo'):
        """
        由于部分卖家禁用了由卖家发起报价，因此不推荐使用此API
        :param sell_order_id:
        :param goods_id:
        :param price:
        :param pay_method:仅支持buff-alipay或buff-bankcard.
        :param ask_seller_send_offer: 是否要求卖家发送报价
        若为False则为由买家发送报价
        警告：本API并不会自动发起报价，报价需要用户在手机版BUFF上发起！！！
        若卖家禁用了由卖家发起报价，则会自动更改为由买家发送报价！！！
        建议与github.com/jiajiaxd/Buff-Bot配合使用，效果更佳！
        :param game_name: 默认为csgo
        :return:若购买成功则返回'购买成功'，购买失败则返回错误信息
        """
        load = {
            'game': game_name,
            'goods_id': goods_id,
            'price': price,
            'sell_order_id': sell_order_id,
            'token': '',
            'cdkey_id': ''
        }
        if pay_method == 'buff-bankcard':
            load['pay_method'] = 1
        elif pay_method == 'buff-alipay':
            load['pay_method'] = 3
        else:
            raise ValueError('Invalid pay_method')
        headers = copy.deepcopy(self.session.headers)
        headers['accept'] = 'application/json, text/javascript, */*; q=0.01'
        headers['content-type'] = 'application/json'
        headers['dnt'] = '1'
        headers['origin'] = 'https://buff.163.com'
        headers['referer'] = 'https://buff.163.com/goods/' + str(goods_id) + '?from=market'
        headers['x-requested-with'] = 'XMLHttpRequest'
        # 获取最新csrf_token
        self.session.get('https://buff.163.com/api/message/notification')
        self.session.cookies.get('csrf_token')
        headers['x-csrftoken'] = self.session.cookies.get('csrf_token')
        response = json.loads(
            self.session.post('https://buff.163.com/api/market/goods/buy', json=load, headers=headers).text)
        bill_id = response.get('data').get('id')
        self.session.get('https://buff.163.com/api/market/bill_order/batch/info', params={'bill_orders': bill_id})
        headers['x-csrftoken'] = self.session.cookies.get('csrf_token')
        time.sleep(0.5)  # 由于Buff服务器处理支付需要一定的时间，所以一定要在这里加上sleep，否则无法发送下一步请求
        if ask_seller_send_offer:
            load = {
                'bill_orders': [bill_id],
                'game': game_name
            }
            response = self.session.post('https://buff.163.com/api/market/bill_order/ask_seller_to_send_offer',
                                         json=load, headers=headers)
        else:
            load = {
                'bill_order_id': bill_id,
                'game': game_name
            }
            response = self.session.post('https://buff.163.com/api/market/bill_order/notify_buyer_to_send_offer',
                                         json=load, headers=headers)
        response = json.loads(response.text)
        if response.get('msg') is None and response.get('code') == 'OK':
            return "购买成功"
        else:
            return response

    def get_notification(self) -> dict:
        """
        获取notification
        :return: dict
        """
        return json.loads(self.session.get("https://buff.163.com/api/message/notification").text).get('data')

    def get_steam_trade(self) -> dict:
        return json.loads(self.session.get("https://buff.163.com/api/market/steam_trade").text).get('data')




def runTask():
    buff_account = BuffAccount(buffcookie=readCookie())
    strGoodsIds = readGoodsIds()
    if strGoodsIds != '':
        items = json.loads(strGoodsIds)
        for item in items:
            id =item['id']
            goodsItems = buff_account.get_sell_order_paintseed(id,'499')
            print(goodsItems)

# 定义定时任务的线程
def scheduled_task():
    while True:
        now = datetime.now()
        # 获取下一次执行的时间
        if now.hour == 20 and 0 <= now.minute < 60:  # 确保在8点到9点之间
            runTask()
            time.sleep(500)  # 等待10分钟
        elif now.hour >= 9:  # 如果当前时间已经过了9点，结束线程
            print("Finished scheduled task for the day.")
            break
        else:
            # 休眠1分钟，降低CPU使用率
            time.sleep(60)

# 创建一个线程来运行调度任务
# scheduler_thread = threading.Thread(target=scheduled_task)
# scheduler_thread.start()








if __name__ == '__main__':
    print("aa")

    runTask()


    # print(current_time_milliseconds)

    # 将当前时间转换为时间戳
    # timestamp = now.timestamp()
    #
    # dt_object = datetime.fromtimestamp(int(timestamp))
    # print(dt_object.timestamp())
    #
    # getBuffData2()
    # cookie = '__root_domain_v=.163.com; _qddaz=QD.117517051952619; wyy_uid=183e3e37-560f-4a26-a451-33c179da28bf; locale=zh_CN; nts_mail_user=znxitec@163.com:-1:1; NTES_P_UTID=SflZOov9vhd5ShOmIlzf8aOzdMBW4O3j|1722305664; P_INFO=m13545383736@163.com|1722494276|0|unireg|00&99|null&null&null#hub&420100#10#0#0|135736&1||13545383736@163.com; NTES_CMT_USER_INFO=1199150768%7C%E6%9C%89%E6%80%81%E5%BA%A6%E7%BD%91%E5%8F%8B17upqM%7Chttp%3A%2F%2Fcms-bucket.nosdn.127.net%2F2018%2F08%2F13%2F078ea9f65d954410b62a52ac773875a1.jpeg%7Cfalse%7CbTEzNTQ1MzgzNzM2QDE2My5jb20%3D; Device-Id=VfSHlijBdJioa21Ljzjg; Locale-Supported=zh-Hans; game=csgo; remember_me=U1079398009|nSwY8onRYrcty6ZXzso5bo8xzk1YqB84; session=1-oigMHiFAYeH5hoBrre4FpF2UIYhTrGxBA1c37LE2OUOE2023280929; csrf_token=IjYxMzkwMGFlY2E3NjAxMzM0ZWI1MzQ1NzIzODkyZjNmNzUyNDc4YmYi.Z0qCEg.QLANhSFM7TdPXWqUXpdopoTAQGk'
    # writeCookie(cookie)
    # print(readCookie())

    # writeSearchGoodsIds(ItemGoods(id='111',name="商品2333"))
    # writeSearchGoodsIds(ItemGoods(id='35898',name="商品"))
    # writeSearchGoodsIds(ItemGoods(id='3543898',name="商品432"))
    # # deleteSearchGoodsIds('111')
    # print(readGoodsIds())





    # buff_account = BuffAccount(buffcookie=cookie)
    # data = buff_account.get_sell_order('39202')
    # # items = data['items']
    # # for item in items:
    # #     print(f"{item['price']}")
    # # time.sleep(5)
    #
    # data = buff_account.get_sell_order('35898')
    #
    # items = data['items']
    #
    # for item in items:
    #     print(f"{item['price']}   {item['asset_info']['paintwear']}")