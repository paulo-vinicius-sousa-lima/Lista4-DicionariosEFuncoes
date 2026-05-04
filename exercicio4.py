#EXERCÍCIO 4

import math

def soma(a, b): return a + b
def subtracao(a, b): return a - b
def multiplicacao(a, b): return a * b
def divisao(a, b): return a / b
def resto(a, b): return a % b
def potencia(a, b): return a ** b
def logaritmo(a, b=math.e): return math.log(a, b)

def raiz(a): return math.sqrt(a)
def fatorial(a): return math.factorial(int(a))
def seno(a): return math.sin(math.radians(a))
def cosseno(a): return math.cos(math.radians(a))
def tangente(a): return math.tan(math.radians(a))

def aplicar_operacao(*args, operacao):
    """
    Recebe os numeros como argumentos posicionais e a funcao 
    de operacao como argumento nomeado.
    """
    try:
        return operacao(*args)
    except TypeError:
        return "Erro: Numero de parametros incorreto para esta operacao."
    except Exception as e:
        return f"Erro ao realizar operacao: {e}"
    
res_soma = aplicar_operacao(10, 5, operacao=soma)
res_pot = aplicar_operacao(2, 3, operacao=potencia)
res_log = aplicar_operacao(100, 10, operacao=logaritmo)

res_fat = aplicar_operacao(5, operacao=fatorial)
res_raiz = aplicar_operacao(25, operacao=raiz)
res_seno = aplicar_operacao(90, operacao=seno)

print(f"Soma (10+5): {res_soma}")
print(f"Potencia (2^3): {res_pot}")
print(f"Fatorial de 5: {res_fat}")
print(f"Raiz de 25: {res_raiz}")
print(f"Seno de 90°: {res_seno}")
print(f"Log de 100 na base 10: {res_log}")
