class Aluno:
    def adicionar_nota(self, nota):
        self.notas.append(nota)

    def calcular_media(self):
        soma = 0
        for nota in self.notas:
            soma = soma + nota
        return soma / len(self.notas)

    def situacao(self):
        media = self.calcular_media()
        if media >= 7:
            return "Aprovado"
        if media >= 5:
            return "Recuperação"
        return "Reprovado"

ana = Aluno()
bruno = Aluno()

ana.nome = "Ana"
ana.ra = 1234
ana.notas = []

bruno.nome = "Bruno"
bruno.ra = 5678
bruno.notas = []

ana.adicionar_nota(8)
ana.adicionar_nota(9)
bruno.adicionar_nota(4)
bruno.adicionar_nota(6)

print(ana.nome, ana.calcular_media(), ana.situacao())        # Ana 8.5 Aprovado
print(bruno.nome, bruno.calcular_media(), bruno.situacao())  # Bruno 5.0 Recuperação
print(ana.notas)     # [8, 9]
print(bruno.notas)   # [4, 6]
print(ana is bruno)  # False