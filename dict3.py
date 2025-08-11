dict1 = {'Name': 'Zara', 'Age': 7, 'Class': 'First'}

dict1['Age'] = 8 # 更新
dict1['School'] = "广州工程" # 增加

 
print ("dict1['Age']: ", dict1['Age'])
print ("dict1['School']: ", dict1['School'])

#以上实例输出结果：
#dict['Age']:  8
#dict['School']:  广州工程



del dict1['Name'] # 删除键是'Name'的条目

print(str(dict1))

dict1.clear()     # 清空词典所有条目

print(str(dict1))


del dict1         # 删除词典,用del后字典不再存在：

try:
    print(str(dict1))
except:
    print("不存在字典dict1")
