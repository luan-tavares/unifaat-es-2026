ascii_parcial = {"A": 65, "a": 97, "0": 48}
print(ascii_parcial["A"])   # 65

aluno = {"nome": "Ana", "ra": 1234, "nota": 8.5}
aluno["nota"] = 9.0                       # altera um valor
print(aluno["nome"])                      # Ana
print(aluno.get("email", "sem e-mail"))   # consulta segura, com valor padrão

aluno2 = {"nome": "Matheus", "ra": 4321, "nota": 10, "email": "matheus@example.com"}
print(aluno2.get("email", "sem e-mail"))   # consulta segura, com valor padrão