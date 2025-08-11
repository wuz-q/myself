from selenium import webdriver

driver = webdriver.Chrome()                 # 打开chrome浏览器
driver.get('https://www.ptpress.com.cn')    # 访问指定页面

with open('tmp/page_source.txt', 'w', encoding='utf-8') as f:  # 将网页源码写至磁盘
    f.write(driver.page_source)

windows = driver.window_handles         # 当前浏览器打开的所有窗口
driver.switch_to.window(windows[0])     # 跳转至指定浏览器窗口

# 导入相应类/模块/函数
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(driver, 10)      # 设置等待时长
confirm_btn = wait.until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, '#master > div.list > div:nth-child(1) > div > a > div > img')   # 定位按钮位置
    )
)
confirm_btn.click()    # 点击操作

# 定位搜索框位置
search_btn = driver.find_element_by_css_selector(
    '#header > div.container > div > div.col-md-8.tools > div.search > input[type=text]'
)
search_btn.send_keys('Python网络爬虫')   # 将关键字填入搜索框进行搜索

confirm_btn = wait.until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, '#header > div.container > div > div.col-md-8.tools > div.search > button')   # 定位按钮位置
    )
)
confirm_btn.click()    # 点击操作
