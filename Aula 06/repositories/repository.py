from pymongo import InsertOne

class Repository:
    def __init__(self, database):
        # define a collection (tabela) que este repositório vai gerenciar
        self.collection = database['projetos']

    def insert_one(self, projeto):
        is_valid, msg = projeto.validacao()
        if not is_valid:
            raise ValueError(msg)
        
        resultado = self.collection.insert_one(projeto.dicionario())
        return resultado.inserted_id
    
    def insert_many(self, projetos):
        documentos = []
        for p in projetos:
            is_valid, msg = p.validacao()
            if not is_valid:
                raise ValueError("ERRO NO PROJETO '{}': {}".format(p.nome, msg))
            documentos.append(p.dicionario())

        if documentos:
            result = self.collection.insert_many(documentos)
            return result.inserted_ids
        return []
    
    def insert_bulk(self, projetos):
        operacoes = []
        for p in projetos:
            is_valid, msg = p.validacao()
            if not is_valid:
                raise ValueError(("ERRO NO PROJETO '{}': {}".format(p.nome, msg)))
            # cria a operação de inserção sem executar ainda
            operacoes.append(InsertOne(p.dicionario()))

            if operacoes:
                result = self.collection.bulk_write(operacoes)
                return result.inserted_count
            return 0
        