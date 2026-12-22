from math import sqrt, pi, sin, cos

# Calc a raiz quadrada da soma de dois números
x = float(input("Enter a number: "))
y = float(input("Enter another number: "))
z = sqrt(x+y)
print(f"The square root of {x} + {y} is {z}")

# Calc o perímetro de um círculo
radius = float(input("Enter the radius of the circle: "))
perimeter = 2 * pi * radius
print(f"The perimeter of the circle is {perimeter}")

# Calc a expressão
expressao = sqrt(28)-sqrt(63)+sqrt(32)
print(f"The result of the expression is {expressao}")

# Calc o seno e cosseno de um ângulo
angle = float(input("Enter an angle in degrees: "))
# Convertendo o ângulo para radianos
radians = angle * (pi / 180)
seno = sin(radians)
coseno = cos(radians)
print(f"The sine of {angle} degrees is {seno}")
print(f"The cosine of {angle} degrees is {coseno}")
