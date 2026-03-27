from tabulate import tabulate
class Aluno:
    def __init__(self, nome, nota1, nota2):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2
        self.media = (nota1 + nota2) / 2
        
    def verificar_status(self):
        
        if self.media >= 7:
            return "Aprovado"
        else:
            return "Reprovado"            

class Aluno_passado:
    def __init__(self, objeto_aluno):
        self.nome = objeto_aluno.nome
        self.media = objeto_aluno.media
        self.status = objeto_aluno.verificar_status()
aluno_atual = Aluno("Carlos", 8, 9)
historico = Aluno_passado(aluno_atual) 

print(f"O aluno {historico.nome} foi salvo no histórico como: {historico.status}")

