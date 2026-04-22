# aluno: marlon da silva

from datetime import datetime

class Projeto:
    def __init__(self, nome, descricao, tecnologias, status="Ativo"):
        self.nome = nome
        self.descricao = descricao
        self.tecnologias = tecnologias if tecnologias is not None else []
        self.status = status
        self.data_cadastro = datetime.now()

    def validacao(self):
        # validação de campos obrigatórios e tipos
        if not self.nome or not isinstance(self.nome, str):
            return False, "NOME é obrigatório e deve ser um texto válido."
        if not self.descricao or not isinstance(self.descricao, str):
            return False, "DESCRIÇÃO é obrigatória."
        if not isinstance(self.tecnologias, list):
            return False, "TECNOLOGIAS deve ser uma lista. Exemplo: (['Python', 'MongoDB'])."
        return True, "DADOS VÁLIDOS."

    def dicionario(self):
        return {
            "nome": self.nome,
            "descricao": self.descricao,
            "tecnologias": self.tecnologias,
            "status": self.status,
            "data_cadastro": self.data_cadastro.isoformat()
        }
    
