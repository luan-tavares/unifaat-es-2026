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