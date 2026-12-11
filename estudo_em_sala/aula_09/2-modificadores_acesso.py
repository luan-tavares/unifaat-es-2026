class ItemConvencao:
    def __init__(self, nome):
        self.nome = nome       # público
        self._pai = None       # protegido (convenção)
        self.__filhos = []     # privado (renomeado)


item = ItemConvencao("Users")
item._pai = "lixo"             # a convenção pede para não, mas nada impede
#print(item.__filhos)           # AttributeError: não existe com esse nome
print(item._ItemConvencao__filhos)   # [] : o nome renomeado

class ItemConvencao:
    def _anexar(self, filho):          # protegido: assunto da família
        self.__filhos.append(filho)

    def __conferir(self):              # privado: assunto só desta classe
        return len(self.__filhos) >= 0

    