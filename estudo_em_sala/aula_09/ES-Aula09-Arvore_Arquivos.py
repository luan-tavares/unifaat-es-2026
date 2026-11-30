from abc import ABC, abstractmethod


# INTERFACE: qualquer classe Medivel precisa implementar tamanho().
class Medivel(ABC):
    __slots__ = ()

    @abstractmethod
    def tamanho(self):
        pass


# HERANCA: Item e a classe-base de Pasta e Arquivo.
class Item(Medivel):
    __slots__ = ("__nome", "__pai")

    def __init__(self, nome, pai=None):
        self.__validar_nome(nome)
        self.__nome = nome
        self.__pai = None
        if pai is not None:
            self.mover_para(pai)

    def __validar_nome(self, nome):  # metodo privado
        if not isinstance(nome, str) or nome == "" or "/" in nome:
            raise ValueError(f"Nome invalido: {nome!r}")

    @property
    def nome(self):  # getter
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):  # setter com validacao
        self.__validar_nome(novo_nome)
        self.__nome = novo_nome

    @property
    def pai(self):  # somente leitura
        return self.__pai

    def mover_para(self, destino):
        if not isinstance(destino, Pasta):
            raise ValueError("O destino precisa ser uma pasta")
        atual = destino
        while atual is not None:
            if atual is self:
                raise ValueError("Uma pasta nao pode ser movida para dentro dela mesma")
            atual = atual.pai
        if self.__pai is destino:
            return
        if self.__pai is not None:
            self.__pai._remover(self)
        destino._receber(self)
        self.__pai = destino

    def caminho(self):
        if self.__pai is None:
            return self.__nome
        return self.__pai.caminho() + "/" + self.__nome

    def profundidade(self):
        if self.__pai is None:
            return 0
        return self.__pai.profundidade() + 1

    def mostrar(self):
        print("    " * self.profundidade() + self.nome)

    def __repr__(self):
        return f"{type(self).__name__}(nome={self.nome!r})"


class Pasta(Item):
    __slots__ = ("__filhos",)

    def __init__(self, nome, pai=None):
        self.__filhos = []
        super().__init__(nome, pai)

    @property
    def filhos(self):
        return tuple(self.__filhos)  # tupla: nao permite append()

    def _receber(self, item):  # protegido por convencao
        self.__filhos.append(item)

    def _remover(self, item):
        self.__filhos.remove(item)

    def tamanho(self):  # polimorfismo: soma os filhos
        return sum(filho.tamanho() for filho in self.__filhos)

    def mostrar(self):  # sobrescrita: inclui "/" e mostra filhos
        print("    " * self.profundidade() + self.nome + "/")
        for filho in self.__filhos:
            filho.mostrar()


class Arquivo(Item):
    __slots__ = ("__bytes",)

    def __init__(self, nome, tamanho_bytes, pai=None):
        if not isinstance(tamanho_bytes, int) or tamanho_bytes < 0:
            raise ValueError("O tamanho deve ser um inteiro nao negativo")
        self.__bytes = tamanho_bytes
        super().__init__(nome, pai)

    def tamanho(self):  # polimorfismo: devolve os proprios bytes
        return self.__bytes


class Lixeira(Medivel):
    __slots__ = ("__descartados",)

    def __init__(self):
        self.__descartados = []

    def descartar(self, arquivo):
        self.__descartados.append(arquivo)

    def tamanho(self):
        return sum(arquivo.tamanho() for arquivo in self.__descartados)


def espaco_total(coisas):
    return sum(coisa.tamanho() for coisa in coisas)


# MESMA ARVORE DA AULA 08
# Pasta e Arquivo substituem o antigo booleano eh_pasta.
disco = Pasta("C:")
usuarios = Pasta("Users", disco)
desktop = Pasta("Desktop", usuarios)
trabalhos = Pasta("Trabalhos", desktop)
notas = Arquivo("notas.txt", 120, desktop)
tf = Arquivo("tf-08.py", 1800, trabalhos)
slide = Arquivo("slide.pdf", 4000, trabalhos)

disco.mostrar()
print(tf.caminho())              # C:/Users/Desktop/Trabalhos/tf-08.py
print(tf.profundidade())         # 4
print(len(trabalhos.filhos))     # 2
trabalhos.mostrar()
print(len(disco.filhos))         # 1
print(repr(tf))                  # Arquivo(nome='tf-08.py')

print(tf.tamanho())              # 1800
print(trabalhos.tamanho())       # 5800

lixeira = Lixeira()
lixeira.descartar(Arquivo("temporario.log", 40))
print(espaco_total([notas, trabalhos, lixeira]))  # 5960

tf.nome = "tf-09-final.py"      # setter valido
print(tf.nome)                   # tf-09-final.py
tf.mover_para(desktop)           # move com seguranca
print(tf.caminho())              # C:/Users/Desktop/tf-09-final.py
print(len(trabalhos.filhos))     # 1

# Experimentos de erros (descomente um de cada vez):
# tf.nome = ""                   # ValueError: nome invalido
# tf.pai = trabalhos             # AttributeError: pai sem setter
# tf.altura = 1.70               # AttributeError: __slots__ impede
# trabalhos.filhos.append(tf)    # AttributeError: tuple nao tem append
# usuarios.mover_para(trabalhos) # ValueError: ciclo na arvore
# tf.mover_para(notas)           # ValueError: arquivo nao recebe itens
# Medivel()                       # TypeError: interface abstrata
