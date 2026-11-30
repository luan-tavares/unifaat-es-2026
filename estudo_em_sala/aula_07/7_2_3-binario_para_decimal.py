def binario_para_decimal(binario):
    decimal = 0
    posicao = 0
    for digito in reversed(binario):
        decimal += int(digito) * 2 ** posicao
        posicao += 1
    return decimal


print(binario_para_decimal("101101"))   # 45