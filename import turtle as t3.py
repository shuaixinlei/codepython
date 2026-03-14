import turtle as t
t.speed("fastest")
#t.pensize(2)
t.pencolor("red")
t.fillcolor("yellow")
t.begin_fill()
for i in range(100):
    t.forward(i*2)
    t.left(90)
t.end_fill()
t.done()