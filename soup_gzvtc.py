from bs4 import BeautifulSoup
import requests


response = requests.get('https://www.gzvtc.edu.cn/xwzx/xxxw.htm')
response.encoding = 'utf-8'
htmltxt = response.text
#print(htmltxt)
    
soup = BeautifulSoup(htmltxt,"lxml")


news_list = soup.select('.imgList-info')
#print(news_list)


for news in news_list:
    #print(news)
    
    aa = news.select('h3')[0].string  #将新闻标题存储在变量aa中
    print('\n标题：'+aa)
    strr = news.select('p')[0].get_text()
    print('内容：'+strr)
    
