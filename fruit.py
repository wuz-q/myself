fruit=float(input("请输入购买水果的重量（斤）："))
if fruit<=10:
    total=10*fruit
    print("购买水果的费用为：",total)
else:
    total=100+((fruit-10)*8)
    print("购买水果的费用为：",total)
