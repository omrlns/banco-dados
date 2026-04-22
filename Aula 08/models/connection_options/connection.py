from pymongo import MongoClient
from .mongo_db_configs import mongo_db_infos

class DBConnectionHandler:
    def __init__(self) -> None:
        self.__connection_string = mongo_db_infos["MONGO_URI"]
        self.__database_name = mongo_db_infos["DATABASE_NAME"]
        self.__client = None
        self.__db_connection = None

    def connect_to_db(self):
        self.__client = MongoClient(self.__connection_string)
        self.__db_connection = self.__client[self.__database_name]

    def get_db_connection(self):
        return self.__db_connection
    
# instanciando e criando uma conexão para facilitar a importação
db_connection_handler = DBConnectionHandler()
db_connection_handler.connect_to_db()        