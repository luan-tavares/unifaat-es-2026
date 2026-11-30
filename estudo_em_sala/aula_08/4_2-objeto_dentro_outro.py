class Aluno:
    def __init__(self, nome, ra):
        self.nome = nome
        self.ra = ra
        self.notas = []

    def adicionar_nota(self, nota):
        self.notas.append(nota)

    def calcular_media(self):
        soma = 0
        for nota in self.notas:
            soma = soma + nota
        return soma / len(self.notas)


ana = Aluno("Ana", 1234)
ana.adicionar_nota(8)
ana.adicionar_nota(9)
print(ana.nome, ana.calcular_media())   # Ana 8.5

class Professor:
    def __init__(self, nome):
        self.nome = nome


class Turma:
    def __init__(self, nome, professor):
        self.nome = nome
        self.professor = professor
        self.alunos = []

    def matricular(self, aluno):
        self.alunos.append(aluno)


luan = Professor("Luan")
turma = Turma("ADS 2º semestre", luan)
turma.matricular(ana)
print(turma.professor.nome)    # Luan
print(turma.alunos[0].nome)    # Ana