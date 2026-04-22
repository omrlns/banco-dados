# aluno = "marlon da silva"

from typing import Dict, List

class ProjetosRepository:
    def __init__(self, db_connection) -> None:
        self.__collection_name  = "projetos"
        self.__db_connection = db_connection

    def insert_document(self, document: Dict) -> Dict:
        # insere um documento para ser utilizado nos testes
        collection = self.__db_connection.get_collection(self.__collection_name)
        collection.insert_one(document)
        return document
    
    def find_all(self) -> List[Dict]:
        # busca todos os documentos sem filtro
        collection = self.__db_connection.get_collection(self.__collection_name)
        data = collection.find()
        return list(data)
    
    def find_by_tag(self, tag: str) -> List[Dict]:
        # busca documentos filtrando por uma tag específica
        collection = self.__db_connection.get_collection(self.__collection_name)
        # o filtro é passado no formato de dicionário
        data = collection.find({"tags": tag})
        return list(data)
    
    def find_with_projection(self) -> List[Dict]:
        # busca documentos mas retorna apenas o nome do projeto e a data
        collection = self.__db_connection.get_collection(self.__collection_name)
        # o segundo paramêtro do find é uma projeção (0 oculta, 1 exibe)
        data = collection.find({}, {"_id": 0, "nome_projeto": 1, "data_cadastro": 1})
        return list(data)
    
    def find_with_pagination_and_sort(self, page: int, limit_per_page: int) -> List[Dict]:
        # busca com ordenação e paginação (skip e limit)
        collection = self.__db_connection.get_collection(self.__collection_name)
        skip_amount = (page - 1) * limit_per_page
        # sort([("campo", 1 para ASC ou -1 para DESC)])
        data = collection.find().sort([("data_cadastro", -1)]).skip(skip_amount).limit(limit_per_page)
        return list(data)
    
    def update_document(self, filter_query: Dict, updates: Dict) -> int:
        # atualiza um documento com base em um filtro
        collection = self.__db_connection.get_collection(self.__collection_name)
        # utilizando o operador $set do MongoDB para alterar apenas os campos especificados
        result = collection.update_one(filter_query, {"$set": updates})
        return result.modified_count

    def delete_document(self, filter_query: Dict) -> int:
        # remove um documento do banco de dados
        collection = self.__db_connection.get_collection(self.__collection_name)
        result = collection.delete_one(filter_query)
        return result.deleted_count
