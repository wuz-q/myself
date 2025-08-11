import random
num = random.randint(1,10)
i=-1
while (i!=num):
    i=int(input('请输入一个整数：'))
    if i==num:
        print('猜对了')   
    elif i<num:
        print('猜小了')
    elif i>num:
        print('猜大了')
