import math
class Calculadora:
    

    def soma(self, a, b):
            return a + b

    def subtracao(self, a, b):
        return a - b

    def multiplicacao(self, a, b):
        return a * b

    def divisao(self, a, b):
        if b == 0:
            raise ValueError("Divisão por zero não é permitida")
        return a / b

    def potenciacao(self, base, expoente):
        return base ** expoente

    def raiz_quadrada(self, numero):
        if numero < 0:
            raise ValueError("Não é possível calcular a raiz quadrada de um número negativo")
        return math.sqrt(numero)

    def media(self, lista):
        if not lista:
            raise ValueError("A lista está vazia")
        return sum(lista) / len(lista)