import turtle as t
t.pencolor("cyan")
t.fillcolor("pink")
t.speed("fastest")
t.begin_fill()
while True:
    t.forward(300)
    t.right(170)
    if abs(t.pos()) < 1:
        break
t.end_fill()
t.done()
