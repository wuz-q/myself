import requests
from bs4 import BeautifulSoup

url='https://news.gcc.edu.cn/xxxw/index.htm'

search_data={'query':'我','ie':'utf-8'}

try:
    search_res=requests.get(url,params =search_data)
    print(search_res)
    html=search_res.text
    print("网页打开，搜到东西了！")

except:
    html='网页没有打开！'


soup = BeautifulSoup(html,"lxml")


news_list = soup.select('.search01')
#print(news_list)

n=0
for news in news_list:
    #print(news)
    
    aa = news.select('h2')[0].get_text()  #将新闻标题存储在变量aa中
    print('\n标题：'+aa)
    strr = news.select('p')[0].get_text()
    print('内容：'+strr)

    n=n+1
    if n>10:
        break
    
