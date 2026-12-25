from typing import Any

import requests


class yyAccount:
    def __init__(self, token: str):
        self.url = "https://api.youpin898.com/api/homepage/pc/goods/market/queryOnSaleCommodityList"
        self.headers = {
            "accept": "application/json",
            "authorization": token if token.startswith("Bearer ") else f"Bearer {token}",
        }

    def isTokenOk(self) -> bool:
        try:
            response = requests.get(
                "https://api.youpin898.com/api/youpin/pc/inventory/getUserIsMergeCustomerConfigs",
                headers=self.headers, timeout=15, allow_redirects=False,
            )
            if response.status_code != 200:
                return False
            body = response.json()
            return isinstance(body, dict) and body.get("code") == 0
        except (requests.RequestException, ValueError):
            # The body and exception can contain account details.
            return False

    def get_sell_order(self, item, paintSeed) -> Any | None:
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
            response = requests.post(
                self.url, headers=self.headers, json=data, timeout=15, allow_redirects=False
            )
            if response.status_code != 200:
                return None
            body = response.json()
            return body.get("Data") if isinstance(body, dict) else None
        except (requests.RequestException, ValueError):
            return None
