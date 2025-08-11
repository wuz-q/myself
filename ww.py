from bs4 import BeautifulSoup
import requests
import xlwt

filename=xlwt.Workbook()
sheet=filename.add_sheet("test")

url ='https://news.gcc.edu.cn/cms/web/search/index.jsp'
search_data = {'query':'我校','ie':'utf-8'}

search_res=requests.get(url,params = search_data).text
    
soup = BeautifulSoup(search_res,"lxml")


news_list = soup.select('.search01')

n=0
for news in news_list:
  
    aa = news.select('h2')[0].get_text() 
    print('\n标题：'+aa)
    sheet.write(n,0,aa)
    strr = news.select('p')[0].get_text()
    print('内容：'+strr)
    sheet.write(n,1,strr)

    
    n += 1
    if n > 10:
        break
filename.save("test1.xls")
