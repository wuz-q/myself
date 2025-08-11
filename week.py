week='星期一星期二星期三星期四星期五星期六星期日 '

day=int(input('请输入数字（1-7）：'))

if 1<=day<=7:
    i=(day-1)*3
    print(week[i:i+3])
else:
    print('输入有误！！')
