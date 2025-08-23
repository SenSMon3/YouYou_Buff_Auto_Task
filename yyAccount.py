import json
from typing import Any

import requests


class yyAccount:
    """
    支持自定义User-Agent
    参数为悠悠有品的Authorization Token
    参考格式：
    eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...
    若报错，可能是因为Token无效、过期或服务器拒绝访问，请重新获取Token。

    附：
    悠悠有品的每个商品的每种磨损（品质）均有一个独立的goods_id,每一件商品都有一个独立的id
    """

    def __init__(self, token:str):
        self.url='https://api.youpin898.com/api/homepage/pc/goods/market/queryOnSaleCommodityList'
        # 确保token格式正确，添加Bearer前缀（如果没有）
        if not token.startswith('Bearer '):
            token = f'Bearer {token}'
        self.headers={
            'accept': 'application/json, text/plain, */*',
            'accept-encoding': 'gzip, deflate, br, zstd',
            'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'app-version': '5.26.0',
            'appversion': '5.26.0',
            'connection': 'keep-alive',
            'host': 'api.youpin898.com',
            'origin': 'https://www.youpin898.com',
            'referer': 'https://www.youpin898.com/',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-site',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
            'apptype': '1',
            #'authorization': 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJqdGkiOiJmZmNjZjE2ZGRiNDU0OWExYmRhYjQ5ZmQ1MTk3ZWI5NCIsIm5hbWVpZCI6IjI5MzU0ODQiLCJJZCI6IjI5MzU0ODQiLCJ1bmlxdWVfbmFtZSI6IllQMDAwMjkzNTQ4NCIsIk5hbWUiOiJZUDAwMDI5MzU0ODQiLCJ2ZXJzaW9uIjoidjhBIiwibmJmIjoxNzU1OTE4MDU4LCJleHAiOjE3NTU5MTk4NTgsImlzcyI6InlvdXBpbjg5OC5jb20iLCJkZXZpY2VJZCI6IjU1MTU2ZjVjLTAyZjctNDNkNy1hYzM3LTQyNmNlMmMxNWUyOCIsImF1ZCI6InVzZXIifQ.WUUC8ie2GmJMbfSZ-g-ACTqNj7yCmZPOAJdkbKNdBgc',
            'authorization': token,
            'b3': 'bdf6f3610caa48b08c5ac4202d9d2aa6-0c982e6196c910f8-1',
            'deviceid': '55156f5c-02f7-43d7-ac37-426ce2c15e28',
            'deviceuk': '5FOZPfY18btRvONge0VeauyEhSJggWf0pPlTjaQ84Q2xNdPszDAd6h92JcRmroT1L',
            'platform': 'pc',
            'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'secret-v': 'h5_v1',
            'traceparent': '00-bdf6f3610caa48b08c5ac4202d9d2aa6-0c982e6196c910f8-01',
            'tracestate': 'rum=v2&browser&hwztx6svg3@74450dd02fdbfcd&f1a2a2f54e0146d79d82147d76f0d1be&uid_yz9k5uik7ivpdhfr'
        }
        # self.session.headers =
        # try:
        #     self.UserId = json.loads(
        #         self.session.get('https://api.youpin898.com/api/youpin/bff/user/Account/getUserInfoForH5').text).get('Data').get(
        #         'UserId')
        # except :
        #     raise ValueError('Buff登录失败！请稍后再试或检查cookie填写是否正确.')

    def isTokenOk(self)->bool:
        try:
            response = requests.get("https://api.youpin898.com/api/youpin/pc/inventory/getUserIsMergeCustomerConfigs", headers=self.headers)
            print(f"Token验证请求状态码: {response.status_code}")
            print(f"Token验证请求响应: {response.text[:500]}...")  # 只打印前500个字符避免输出过长
            
            # 检查状态码
            if response.status_code != 200:
                print(f"Token验证失败: 状态码非200 ({response.status_code})")
                # 特别处理403错误
                if response.status_code == 403:
                    print("可能原因: Token无效、过期或服务器拒绝访问")
                return False
            
            # 尝试解析JSON
            try:
                response_data = json.loads(response.text)
                if response_data.get('code') !=0:
                    print(f"Token验证失败，错误码: {response_data.get('code')}, 错误信息: {response_data.get('msg')}")
                    # 特别处理84101错误码
                    if response_data.get('code') == 84101:
                        print("解决方案: 登录信息已失效，请重新登录悠悠有品官网获取最新Token")
                        print("获取方法: 登录https://www.youpin898.com/后，通过浏览器开发者工具的网络请求头中获取Authorization值")
                    return False
                return True
            except json.JSONDecodeError:
                print("Token验证失败: 响应不是有效的JSON格式")
                print("可能原因: API接口变更、Token无效或服务器返回错误页面")
                return False
        except Exception as e:
            print(f"Token验证异常: {str(e)}")
            print("可能原因: 网络问题、服务器不可用或请求被阻止")
            return False



    def get_sell_order(self, item,paintSeed) -> Any | None:
        """
        data = {
                'gameId':"730",
                'listSortType':1,
                'listType':"10",
                'pageIndex':1,
                'pageSize':20,
                'paintSeed':"666",
                'sortType':0,
                'templateId':"2311",
                }
        :return:
        """
        data = {
            'gameId':item['gameId'],
            'listSortType':item['listSortType'],
            'listType':item['listType'],
            'pageIndex':1,
            'pageSize':20,
            'paintSeed':paintSeed,
            'sortType':item['sortType'],
            'templateId':item['templateId'],
        }
        try:
            response = json.loads(requests.post(self.url, headers=self.headers, json=data).text)
            if response.get('Data') is not None:
                return response.get('Data')
            else:
                return None
        except:
            return None