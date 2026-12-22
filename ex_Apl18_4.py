import turtle


def figura1(ecra, origem=(-260, 40)):
    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(origem)
    t.pendown()
    for m in range(100):
        t.forward(m * 2)
        t.left(91)


def figura2(ecra, origem=(40, -120)):
    # Desenha um círculo
    t = turtle.Turtle()
    t.speed(10)
    t.penup()
    t.goto(origem)
    t.pendown()
    conta = 0
    while conta < 360:
        t.forward(2)
        t.left(1)
        conta += 1


def figura3(ecra, origem=(180, 120)):
    # Desenha uma estrela
    st = turtle.Turtle()
    st.speed(6)
    st.penup()
    st.goto(origem)
    st.pendown()
    st.right(75)
    st.forward(100)
    for _ in range(4):
        st.right(144)
        st.forward(100)


def main():
    ecra = turtle.Screen()
    ecra.setup(width=900, height=600)

    figura1(ecra)
    figura2(ecra)
    figura3(ecra)

    ecra.exitonclick()


if __name__ == "__main__":
    main()
