import turtle
import random
turtle.shape('turtle')
turtle.pencolor('Cyan')
colorArr=['4','5','6','7','8','9','A','B','C','D','E','F']


a=0
while a<8:
    i = random.randint(50,100)
    z = random.randint(0,360) 
    x = random.randint(-200,200)
    y = random.randint(-250,250) 
  
    turtle.setheading(z)
    turtle.penup()
    turtle.goto(x,y)
    turtle.pendown()
    
    color="#"
    for j in range(6):
        color=color+colorArr[random.randint(0,11)]
    turtle.fillcolor(color)
    turtle.begin_fill()

    for _ in range(5):
        turtle.forward(i)
        turtle.right(144)
        
    turtle.end_fill()
        
    a=a+1
