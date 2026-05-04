#EXERCÍCIO 5

# Função recursiva
def calcular_termo(n, cache=None):
    if cache is None:
        cache = {0: 0, 1: 1}
    if n in cache:
        return cache[n]
    
    cache[n] = calcular_termo(n - 1, cache) + 2 * calcular_termo(n - 2, cache)
    return cache[n]

# Expressão lambda 
termo_lambda = lambda n, _c={0: 0, 1: 1}: _c[n] if n in _c else _c.update({n: termo_lambda(n-1) + 2 * termo_lambda(n-2)}) or _c[n]

print(f"5o Termo: {calcular_termo(5)}")
print(f"10o Termo (Lambda): {termo_lambda(10)}")
