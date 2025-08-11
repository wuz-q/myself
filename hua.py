import turtle as tt
tt.setup(0.8,0.6)
tt.color("red", "yellow") 
tt.speed(8)

def flower(x,y,jiaodu,cishu):
    tt.penup()
    tt.goto(x,y)
    tt.pendown()
    tt.begin_fill() 
    for _ in range(cishu):
        tt.forward(150)
        tt.left(jiaodu) 
    tt.end_fill()


x=int(input('请输入x的坐标：'))
y=int(input('请输入y的坐标：'))
jiaodu=int(input('请输入旋转角度：'))
cishu=int(input('请输入循环次数：'))

flower(x,y,jiaodu,cishu)
