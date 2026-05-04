#EXERCÍCIO 2

palavras = ["amor", "roma", "mora", "carro", "orça", "orca", "arco"]
anagramas = {}

for item in palavras:
    forma_canonica = tuple(sorted(item))

    if forma_canonica not in anagramas:
        anagramas[forma_canonica] = []
    
    anagramas[forma_canonica].append(item)

for chave, grupo in anagramas.items():
    print(f"{chave}: {grupo}")
