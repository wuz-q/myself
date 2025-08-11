import requests
import chardet

url = 'http://tipdm.com/'   # 目标网址
rq = requests.get(url)      # 生成http请求
print(rq.status_code)       # 响应状态码
print(rq.text)              # 网页源码
print(rq.headers)           # 响应头

with open('tmp/web_data.txt', 'w', encoding='utf=8') as f:   # 将网页源码保存至磁盘
    f.write(rq.text)

# 完善http请求
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/71.0.3578.98 Safari/537.36'}
response = requests.get(url, headers=headers, timeout=2)    # 发起请求
response.encoding = chardet.detect(response.content)        # 设置响应内容的编码


