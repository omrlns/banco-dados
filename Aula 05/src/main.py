# aluno = marlon da silva

import sys, os

# adiciona a raiz do projeto ao path, para que o python encontre as pastas config/models
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import DatabaseManager
from models.projeto import Projeto


def main():
    print("----- INICIANDO PROJETO PyMongo ----\n")

    # instanciando a conexão e gerenciando o banco
    db_manager = DatabaseManager()
    client = db_manager.get_client()

    if client:
        print("[SUCESSO] CONECTADO AO MongoDB COM SUCESSO!\n")

        # listando os databases disponíveis
        print("DATABASES DISPONÍVEIS: ")
        databases = client.list_database_names()
        for db in databases:
            print(" - {}".format(db))

        # instanciando o model para provar que a importação funciona
        novo_projeto = Projeto("Aula 05", "estruturando projeto pymongo")
        print("\nMODEL instanciado com sucesso: {}".format(novo_projeto.dicionario()))

        # fechando a conexão
        db_manager.close()
    else:
        print("\n[FALHA] NÃO FOI POSSÍVEL CONECTAR AO BANCO DE DADOS.")

if __name__ == "__main__":
    main()