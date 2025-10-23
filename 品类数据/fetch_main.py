import pandas as pd
from typing import List
import requests
from .constants import HEADERS, ITEMS_MAPPER


def get_category_items(target_category_id: str) -> List:
    """use id to fetch second level items
    TODO: Maybe not quite sure
    """
    url = f"https://biplugs.ecbis.cn/prod/category/getCategoryById?platform=TX&categoryId={target_category_id}"
    response = requests.get(url, headers=HEADERS)
    return [
        d
        for d in response.json()["data"]
        if d["pid"] == target_category_id.split(",")[-1]
    ]


def request_get_trend_data(categoryId, category_name):
    url = "https://biplugs.ecbis.cn/prod/marketcap/getTrendByCategoryIdNew"
    data = {"cateLevel": 1, "categoryId": str(categoryId), "month": "2024-06"}
    response = requests.post(url, headers=HEADERS, json=data)
    print(category_name)
    if response.json()["data"]:
        pd.DataFrame(response.json()["data"]).to_csv(
            f"./output/{category_name.replace('/','&')}.csv", index=False
        )
    else:
        __import__("ipdb").set_trace()


def main():
    # NOTE: guess 这个是一个序列，从父类到子类的过度 id
    # NOTE: 最终输出到 outputs 文件夹中
    target_category_id = ",".join([ITEMS_MAPPER["厨房/烹饪用具"], ITEMS_MAPPER["厨房储物"]])
    items = get_category_items(target_category_id)
    for ci in items:
        request_get_trend_data(ci["id"], ci["name"])
