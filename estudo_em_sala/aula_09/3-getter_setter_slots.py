class Item:
    def __init__(self, nome, eh_pasta, pai=None):
        if pai is not None and not pai.eh_pasta:
            raise ValueError(pai.nome + " é um arquivo, não pode conter itens")

        self.nome = nome
        self.eh_pasta = eh_pasta
        self.pai = pai
        self.filhos = []

        if pai is not None:
            pai.filhos.append(self)

    def caminho(self):
        if self.pai is None:
            return self.nome
        return self.pai.caminho() + "/" + self.nome

    def profundidade(self):
        if self.pai is None:
            return 0
        return self.pai.profundidade() + 1

    def mostrar(self):
        recuo = "    " * self.profundidade()
        sufixo = ""
        if self.eh_pasta:
            sufixo = "/"
        print(recuo + self.nome + sufixo)

        for filho in self.filhos:
            filho.mostrar()

disco = Item("C:", True)
usuarios = Item("Users", True, disco)
desktop = Item("Desktop", True, usuarios)
trabalhos = Item("Trabalhos", True, desktop)
notas = Item("notas.txt", False, desktop)
tf = Item("tf-08.py", False, trabalhos)
slide = Item("slide.pdf", False, trabalhos)

disco.mostrar()
print(tf.caminho())             # C:/Users/Desktop/Trabalhos/tf-08.py
print(tf.profundidade())        # 4
print(len(trabalhos.filhos))    # 2

trabalhos.mostrar()
print(len(disco.filhos))

class Item:
    __slots__ = ("__nome", "__eh_pasta", "__pai", "__filhos")
    def __init__(self, nome, eh_pasta, pai=None):
        self.__validar_nome(nome)
        self.__nome = nome
        self.__eh_pasta = eh_pasta
        self.__pai = None
        self.__filhos = []

    def __validar_nome(self, nome):
        if nome == "" or "/" in nome:
            raise ValueError("nome inválido: " + repr(nome))

    @property
    def nome(self):                    # getter
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):         # setter com validação
        self.__validar_nome(novo_nome)
        self.__nome = novo_nome

    @property
    def pai(self):                     # só getter: somente leitura
        return self.__pai

    @property
    def filhos(self):
        return tuple(self.__filhos)    # cópia: .append() não existe em tupla

tf.nome = "tf-09-final.py"            # passa: o setter valida e aceita
tf.nome = ""                          # ValueError: nome inválido
tf.pai = None                         # AttributeError: property 'pai' ... has no setter
tf.altura = 1.70                      # AttributeError: ... no attribute 'altura'
trabalhos.filhos.append(tf)           # AttributeError: 'tuple' ... no attribute 'append'
usuarios.mover_para(trabalhos)        # ValueError: não dá para mover para dentro dela mesma

tf.mover_para(desktop)                # o caminho certo

# Mover tf para outra pasta, no braço: quem chama conhece a lista, o pai
# e a ordem certa das operações. Basta esquecer um passo para a árvore ficar torta.
tf.pai.filhos.remove(tf)
desktop.filhos.append(tf)
tf.pai = desktop

class Item:
    __slots__ = ("__nome", "__pai", "__filhos")      # nada de atributo novo

    def __init__(self, nome, pai=None):
        self.__nome = nome                           # privado
        self.__pai = None                            # privado
        self.__filhos = []                           # privado

    @property
    def pai(self):                                   # de fora, só leitura
        return self.__pai

    def mover_para(self, destino):                   # o serviço, com as regras dentro
        if self.__pai is not None:
            self.__pai.__filhos.remove(self)
        destino.__filhos.append(self)
        self.__pai = destino


tf.mover_para(desktop)    # o único caminho: um passo, sem como errar a ordem
tf.pai = desktop          # AttributeError: a cerca está fechada

class Item:
    __slots__ = ("__nome", "__pai")
    # nome, pai, mover_para, caminho, profundidade: o que é comum


class Arquivo(Item):
    __slots__ = ("__bytes",)

    def __init__(self, nome, tamanho_bytes, pai=None):
        self.__bytes = tamanho_bytes
        super().__init__(nome, pai)    # reaproveita o construtor da mãe


class Pasta(Item):
    __slots__ = ("__filhos",)

    def __init__(self, nome, pai=None):
        self.__filhos = []
        super().__init__(nome, pai)