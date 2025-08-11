import requests
from lxml import etree
import pandas as pd

url = 'http://tipdm.com/'     # 目标网站
rq = requests.get(url)        # 生成HTTP请求
print(rq.status_code)         # 响应状态码
print(rq.text)                # 响应的网页源码内容
dom = etree.HTML(rq.text)     # 解析网页
product_name = dom.xpath('//a[@class="tit"]/text()')       # 平台名称
product_desc = dom.xpath('//li/p[@class="desc"]/text()')   # 平台描述

# 将数据装在一个字典中
data = {
    'product_name': product_name,
    'product_desc': product_desc
}

data_frame = pd.DataFrame(data)                                             # 将数据转化成结构化形式（数据框）
data_frame.to_csv('tmp/data_frame.csv', index=None, encoding='utf-8-sig')   # 保存数据