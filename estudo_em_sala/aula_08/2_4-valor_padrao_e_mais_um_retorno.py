def aprovado(media, media_minima=7):
    return media >= media_minima


print(aprovado(8))      # True
print(aprovado(6))      # False
print(aprovado(6, 5))   # True

def menor_e_maior(valores):
    menor = valores[0]
    maior = valores[0]
    for valor in valores:
        if valor < menor:
            menor = valor
        if valor > maior:
            maior = valor
    return menor, maior


minimo, maximo = menor_e_maior([7, 3, 9, 1, 5])
print(minimo, maximo)   # 1 9