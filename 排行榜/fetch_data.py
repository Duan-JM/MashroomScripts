import pandas as pd
import requests

NAME_MAPPER = {
    "rank": "排名",
    "gmv": "销售额",
    "gmvGrow": "销售额环比",
    "gmvYoYGrow": "销售额同比",
    "categoryRatio": "销售额类目占比",
    "visitor": "访客数",
    "visitorGrow": "访客数环比",
    "visitorYoYGrow": "访客数同比",
    "visitorCategoryRatio": "访客数店铺占比",
    "searchVisitor": "搜索访客数",
    "searchVisitorGrow": "搜索访客数环比",
    "searchRatio": "搜索访客数占比",
    "unitPrice": "客单价",
    "unitPriceGrow": "客单价环比",
    "goodsName": "商品名",
    "goodsLink": "商品链接",
    "shopName": "店铺",
    "shopType": "店铺类型",
    "brand": "品牌",
}
URL = "https://biplugs.ecbis.cn/prod/market/insight/getGoodListByCategoryId"
BI_token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ2ZiI6IjRlZjA1NDE3ZTI2YzJiYzY2ZTM4NDkyMzFkOWNmNDkwIiwidXNlcklkIjoiNDg2MjgiLCJjb21wYW55SWQiOiI4MzIyIiwicGF5VHlwZSI6MSwicm9sZUlkIjoiMSIsImRldmljZSI6InBjIn0.qYULhFDsSyw9CtV8X2wiJhvUd70btXofNaUWJ9l0B9Q"
COOKIE = "tfstk=gLQKv1GDy5hLmdIrCyZMZP0fEb7dyMCef95jrLvnVOBOnTQhEDfSyLBRp2x7L_XtFO1k-4rU473JCOFeZ9VeNPWOa6XhrLxMyOBFe3PeEL9RE_sH9r4cT68yPTe0jrx8RhPfeBOSAcNWwQoQsH9RlAHeP-20SLFLeLY5KNQOyPC6QBhBNT9W1AOvCQiBPT96fIOmdUT5F5H6aImSPLOWfF9wNU95FUN95B_YedGBE4IvcffFs-8mP4_99htcTCwfYNRpvK1Iq4g7aBKph69_3KgEh3BpvN4K3BI1MIddX7i6d1bdwBITNc9CNs7VmglfoZ3DExvvZDFOP0oyAC56KHRZR-OrjCp09znr4hPw6KVTh0oyACR9nWem40-a_; rsid=fe0b5775142847a49d35aa50d0dd016669b46011dfd4131947"
HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "en-US,en;q=0.9",
    "BI-token": BI_token,
    "Connection": "keep-alive",
    "Content-Type": "application/json;charset=UTF-8",
    "Cookie": COOKIE,
    "Origin": "https://eachy.ecbis.cn",
    "Referer": "https://eachy.ecbis.cn/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1.1 Safari/605.1.15",
    "X-Requested-With": "XMLHttpRequest",
}


def fetch_month_data(month, category):
    payload = {"categoryId": category, "month": month}
    response = requests.post(URL, headers=HEADERS, json=payload)
    return pd.DataFrame(response.json()["data"]["columnData"])


def map_column_name(data, mapper):
    data = data.rename(columns={k: v for k, v in mapper.items() if k in data.columns})
    return data[list(mapper.values())]


if __name__ == "__main__":
    category = "50025943"
    category = "50002711"
    for year in ["2023", "2024"]:
        for m in [f"{i:02}" for i in range(1, 12)]:
            print(f"{year}-{m}")
            data = fetch_month_data(f"{year}-{m}", category)
            data.to_csv(f"./{category}/{year}-{m}.csv")
