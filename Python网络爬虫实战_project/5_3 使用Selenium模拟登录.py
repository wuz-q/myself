from selenium import webdriver      # 导入库
# 使用Selenium模拟登录

host = 'https://www.ptpress.com.cn/'    # 网站主页
driver = webdriver.Chrome()             # 启动Chrome浏览器
driver.get(host)                        # 访问指定页面
print(driver.page_source)               # 查看网页源代码
