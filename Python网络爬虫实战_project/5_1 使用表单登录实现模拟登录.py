import requests

url = 'https://www.ptpress.com.cn/login'     # 表单提交入口

sess = requests.Session()                    # 生成请求会话
verifyCodeUrl = 'https://www.ptpress.com.cn/kaptcha.jpg?v=0.4123692736213189'    # 验证码地址

# 注意：因为每发送一次新的请求，验证码就会更新一次，故需在同一会话中完成获取验证码和提交表单的操作
rq_code = sess.get(verifyCodeUrl)      # 获取验证码照片
with open('tmp/code.png', 'wb') as f:  # 保存获取的验证码照片
    f.write(rq_code.content)

username = 'username'    # 使用自己的账号名
password = 'password'    # 相应的账户密码
verifyCode = 'pwffn'     # 查看验证码照片，获取验证码

# 将表单数据放置字典中
data = {
    'username': username,
    'password': password,
    'verifyCode': verifyCode
}

rq = sess.post(url, data=data)    # 提交表单数据
print(rq.status_code)             # 响应状态码
print(rq.url)                     # 响应结果的网址
print(rq.text)                    # 响应的文本内容







