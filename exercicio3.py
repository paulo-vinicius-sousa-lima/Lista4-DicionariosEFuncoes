#EXERCÍCIO 3

def multiplicar_polinomios(poli1, poli2):
    resultado = {}
    
    for exp1, coeff1 in poli1.items():
        for exp2, coeff2 in poli2.items():
            novo_expoente = exp1 + exp2
            novo_coeficiente = coeff1 * coeff2
            
            if novo_expoente in resultado:
                resultado[novo_expoente] += novo_coeficiente
            else:
                resultado[novo_expoente] = novo_coeficiente
                
    return {exp: coeff for exp, coeff in resultado.items() if coeff != 0}

p1 = {2: 3, 1: 2, 0: 1}
p2 = {1: 1, 0: 2}

print(multiplicar_polinomios(p1, p2))
