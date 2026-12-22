import turtle

def figura1():
    # Desenha um triângulo
    desenho = turtle.Turtle()
    for n in range(3):
        desenho.forward(150)
        desenho.right(120)
        desenho.speed(1)

def circulo(lado: int):
    count = 0
    while count < 360:
        turtle.forward(2)
        turtle.left(1)
        count += 1

def figura2():
    for i in range(0, 36, 1):
        turtle.speed(100)
        if i % 2 == 0:
            turtle.color("red")
        else:
            turtle.color("blue")
        circulo(50+i)
        turtle.left(20)


figura1()
figura2()
