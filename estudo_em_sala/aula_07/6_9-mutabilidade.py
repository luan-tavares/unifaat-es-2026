# Tipo imutável
numero = 45
antes = id(numero)

numero = 50
depois = id(numero)
print(f'antes: {antes} == depois: {depois}')
print(antes == depois)  # False


# Tipo mutável
numeros = [7, 3, 9]
antes = id(numeros)

numeros[0] = 10
depois = id(numeros)

print(f'antes: {antes} == depois: {depois}')
print(antes == depois)  # True