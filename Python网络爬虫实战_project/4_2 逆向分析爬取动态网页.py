import requests
import json
import pandas as pd

url = 'https://www.ptpress.com.cn/masterpiece/getMasterpieceListForPortal'   # 目标数据文件的url
rq = requests.get(url)           # 发送请求

data = json.loads(rq.text)       # 利用json库将响应数据转为字典
print(type(rq.text))             # 响应结果的数据类型
print(type(data))                # 转化后的数据类型

book_id = [i['bookId'] for i in data['data']]          # 获取所有bookid信息
book_name = [i['bookName'] for i in data['data']]      # 获取所有bookname信息

book_info = pd.DataFrame({'bookId': book_id, 'bookName': book_name})        # 将数据转为DataFrame结构
book_info.to_csv('tmp/book_info.csv', index=False, encoding='utf-8-sig')     # 保存数据
