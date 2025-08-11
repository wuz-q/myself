xuehao =str(input('请输入你的学号：'))

print('\n你的学号是：',xuehao)
print('你的年级是：',xuehao[0:4])

zhuanye= xuehao [4:7]

if zhuanye=='001':
    print ("你的专业是：信息系")
elif zhuanye=='002':
    print("你的专业是：外商系")
elif zhuanye=='003':
    print ("你的专业是：旅游系")
elif zhuanye=='004':
    print ("你的专业是：机电系")
else:
    print ("你的专业是：餐饮系")


print('你的班级是：',xuehao[7:10])

print('你的序号是：',xuehao[10:12])
