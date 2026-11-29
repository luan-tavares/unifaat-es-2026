def situacao(media):
    if media >= 7:
        return "Aprovado"
    if media >= 5:
        return "Recuperação"
    return "Reprovado"


print(situacao(8))   # Aprovado
print(situacao(6))   # Recuperação
print(situacao(3))   # Reprovado

