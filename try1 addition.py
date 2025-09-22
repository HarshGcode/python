import turtle

t = turtle.Turtle()
t.speed('fastest')


t.penup()
t.goto(0,250)
t.pendown()



radius = 45
angle = 10

for i in range(40):
    for j in range(4):
        t.forward(50)
        t.right(90)
        
    t.penup()
    t.right(angle)
    t.forward(radius)
    t.pendown()
    
t.hideturtle()
turtle.done()
    
    