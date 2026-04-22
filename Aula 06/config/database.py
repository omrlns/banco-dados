# aluno: marlon da silva

import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv

# carrega as variáveis de ambiente do arquivo .env
load_dotenv()

class DatabaseManager():
    def __init__(self):
        # busca a uri no .env usando a conexão local como fallback padrão
        self.uri = os.getenv("MONGO_URI=mongodb://localhost:27017/")
        self.client = None

    def get_client(self):
        try:
           # serverSelectionTimeoutMS faz o script falhar rápido caso o banco esteja offline
            self.client = MongoClient(self.uri, serverSelectionTimeoutMS=5000)
            # o comando "ping" força a requisição para testar a conexão real
            self.client.admin.command("ping")
            return self.client
        except ConnectionFailure:
            print("ERRO DE CONEXÃO COM O MongoDB: {}".format(ConnectionFailure))
            return None
        except Exception:
            print("ERRO INESPERADO: {}".format(Exception))
            return None
        
    def close(self):
        if self.client:
            self.client.close()
            print("\n[INFO] CONEXÃO COM O BANCO ENCERRADA.")
    

    