import requests

url = 'https://www.ptpress.com.cn/login'     # 表单提交入口

# 使用Cookie登录方法实现模拟登录
cookie = 'gr_user_id=11fa9300-6728-45f5-ae51-fb035c708ef0; acw_tc=2760825416247768726691454e4a31cdbaddcd221c95c5ac24d9fbb2fb91cd; JSESSIONID=ECEE7F5413FCBB279619FCF26A17ECA5; gr_session_id_9311c428042bb76e=045075db-af1a-492c-9ba5-1c4f013cac5a; gr_session_id_9311c428042bb76e_045075db-af1a-492c-9ba5-1c4f013cac5a=true'
Cookies = {}

# 将Cookie转成字典结构
for i in cookie.split(';'):
    key, value = i.split('=')
    Cookies[key] = value

host = 'https://www.ptpress.com.cn/'        # 网站主页
rq = requests.get(host, cookies=Cookies)    # 以登录状态获取目标网站数据
