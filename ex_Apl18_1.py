import turtle

desenho = turtle.Turtle()
desenho.speed(2)

a = int(input("Valor de a: "))
b = int(input("valor de b: "))

desenho.left(b)
desenho.forward(a)
b = b * 2
desenho.left(b)
desenho.forward(a)
desenho.home()

input("Pressione ENTER para continuar... ")
