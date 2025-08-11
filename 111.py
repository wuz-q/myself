import turtle
import random
colorArr=['4','5','6','7','8','9','A','B','C','D','E','F']


for i in range(9,-1,-1):
    turtle.up() 
    turtle.goto(0,i*-20)  
    turtle.down()
    color="#"
    for j in range(6):
        color=color+colorArr[random.randint(0,11)]
    turtle.fillcolor(color)
    turtle.begin_fill ()    
    turtle.circle(20*(i+1))
    turtle.end_fill ()
    turtle.write(10-i)

turtle.up()
turtle.goto(0,20)  
turtle.down()
turtle.dot()

turtle.hideturtle()
