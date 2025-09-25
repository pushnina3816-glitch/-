import turtle


t = turtle.Turtle()
t.penup()
t.goto(-100, -100) 
t.pendown()


#body
t.color("green")
t.begin_fill()
for _ in range(4):
    t.forward(200)
    t.left(90)
t.end_fill()



#roof
t.penup()
t.goto(-100, 100)
t.pendown()
t.color("brown")
t.begin_fill()
t.left(30)
t.forward(115)
t.right(60)
t.forward(115)
t.end_fill()


#door
t.penup()
t.goto(-25, -100)
t.pendown()
t.begin_fill()
t.setheading(90)
t.forward(80)
t.right(90)
t.forward(50)
t.right(90)
t.forward(80)
t.end_fill()

#window
t.penup()
t.goto(40, 30)
t.pendown()
t.color("blue")
t.begin_fill()
for _ in range(4):
    t.forward(40)
    t.left(90)
t.end_fill()