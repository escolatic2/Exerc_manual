def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


def divisao(a, b):
    if b == 0:
        return "Erro: Divisão por zero não é permitida."
    return a / b


while True:
    print("Escolha a operação:")
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("5. Sair")

    escolha = input("Digite o número da operação desejada (1/2/3/4/5): ")

    if escolha == '5':
        print("Saindo da calculadora.")
        break

    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    if escolha == '1':
        resultado = soma(num1, num2)
        print(f"O resultado da soma é: {resultado}")
    elif escolha == '2':
        resultado = subtracao(num1, num2)
        print(f"O resultado da subtração é: {resultado}")
    elif escolha == '3':
        resultado = multiplicacao(num1, num2)
        print(f"O resultado da multiplicação é: {resultado}")
    elif escolha == '4':
        resultado = divisao(num1, num2)
        print(f"O resultado da divisão é: {resultado}")
    else:
        print("Opção inválida. Por favor, tente novamente.")

    print()  # Linha em branco para melhor legibilidade
