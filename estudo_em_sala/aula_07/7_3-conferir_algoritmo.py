def decimal_para_binario(numero):
    if numero == 0:
        return "0"

    binario = ""
    while numero > 0:
        resto = numero % 2
        binario = str(resto) + binario
        numero = numero // 2

    return binario


print(decimal_para_binario(45))   # 101101
print(decimal_para_binario(10))   # 1010
print(decimal_para_binario(65))   # 1000001 -> o "A" da tabela ASCII

def binario_para_decimal(binario):
    decimal = 0
    posicao = 0
    for digito in reversed(binario):
        decimal += int(digito) * 2 ** posicao
        posicao += 1
    return decimal


print(binario_para_decimal("101101"))   # 45

for n in range(256):
    assert decimal_para_binario(n) == bin(n)[2:]
    assert binario_para_decimal(bin(n)[2:]) == n

print("Os 256 valores de um byte conferem!")