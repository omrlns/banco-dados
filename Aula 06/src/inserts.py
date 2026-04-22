# aluno = marlon da silva
import sys, os

# ajuste do path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import DatabaseManager
from models.projeto import Projeto
from repositories.repository import Repository

def main():
    print("----- INICIANDO PROJETO PyMongo ----\n")
    
    db_manager = DatabaseManager()
    client = db_manager.get_client()
    
    if client:
        # selecionando o banco de dados 'MarlonDB'
        db = client['MarlonDB']
        repo = Repository(db)
        
        # inserção em massa de 10 projetos
        print("CRIANDO 10 PROJETOS FICTÍCIOS...")
        projetos_mock = [
            Projeto("Projeto #{}".format(i), "Descrição da Tarefa #{}".format(i), ["Python", "FastAPI"])
            for i in range(1, 11)
        ]
        
        try:
            ids_inseridos = repo.insert_many(projetos_mock)
            print("\n[SUCESSO] {} DOCUMENTOS INSERIDOS COM SUCESSO!".format(len(ids_inseridos)))
            print("IDs RETORNADOS (ObjectId):")
            for idx, _id in enumerate(ids_inseridos):
                print(" {}: {}".format(idx+1, _id))
        except ValueError as e:
            print("FALHA NA VALIDAÇÃO: {}".format(e))

        # teste proposital de validação
        print("\n----- TESTANDO VALIDAÇÃO (ERRO PROPOSITAL) -----")
        # Criando projeto sem nome e com tecnologias em formato de string (formato inválido)
        projeto_invalido = Projeto(nome="", descricao="teste falho para verificar a validação", tecnologias="apenas python")
        
        try:
            repo.insert_one(projeto_invalido)
        except ValueError as e:
            print("[ERRO CAPTURADO COM SUCESSO] -> {}".format(e))

        db_manager.close()
    else:
        print("\n[FALHA] NÃO FOI POSSÍVEL SE CONECTAR COM O BANCO.")

if __name__ == "__main__":
    main()