# aluno: marlon da silva

from datetime import datetime

class Projeto:
    def __init__(self, titulo, descricao, status="Ativo"):
        self.titulo = titulo
        self.descricao = descricao
        self.status = status
        self.data_cadastro = datetime.now()

    def dicionario(self):
        return {
            "titulo": self.titulo,
            "descricao": self.descricao,
            "status": self.status,
            "data_cadastro": self.data_cadastro.isoformat()
        }
    
