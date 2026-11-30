def decimal_para_binario_lista(numero):
    if numero == 0:
        return "0"

    restos = []
    while numero > 0:
        numero, resto = divmod(numero, 2)
        restos.append(str(resto))

    restos.reverse()
    return "".join(restos)


print(decimal_para_binario_lista(45))   # 101101