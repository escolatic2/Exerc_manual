import turtle

def figura1():
    t = turtle.Pen()
    t.penup()
    x = 40
    y = 40
    t.setpos(x, y)
    t.pendown()
    for m in range(100):
        t.forward(m*2)
        t.left(91)


def figura2():
    # Desenha um círculo
    conta = 0
    while conta < 360:
        turtle.forward(2)
        turtle.left(1)
        conta += 1
        turtle.speed(10)


def figura3():
    # Desenha uma estrela
    st = turtle.Turtle()
    st.right(75)
    st.forward(100)
    for i in range(4):
        st.right(144)
        st.forward(100)


figura1()
figura2()
figura3()
