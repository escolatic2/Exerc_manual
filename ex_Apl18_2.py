import turtle

desenho = turtle.Turtle()
lado = int(input("Valor lado: "))
for i in range(4):
    desenho.forward(lado)
    desenho.left(90)

input("Pressione ENTER para continuar..")
