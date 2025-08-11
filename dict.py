dict1 = {'Name': 'Zara', 'Age': 7, 'Class': 'First'}

print("dict1['Name']: ", dict1['Name'])
print("dict1['Age']: ", dict1['Age'])

#以上实例输出结果：
#dict['Name']:  Zara
#dict['Age']:  7


try:
    print("dict1['Alice']: ", dict1['Alice'])
except:
    print("dict1['Alice']:不存在的键。")




