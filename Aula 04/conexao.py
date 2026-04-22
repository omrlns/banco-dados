#  aluno: marlon da silva

from pymongo import MongoClient
from datetime import datetime

try:
    # conexão
    client = MongoClient("mongodb://localhost:27017/")
    database = client["MarlonDB"]
    collection = database["produtos"]

    # teste de conexão
    print("----- TESTE DE CONEXÃO -----")
    print("Databases Disponíveis:", client.list_database_names())
    print("CONEXÃO BEM-SUCEDIDA!\n")
    
    # inserção (e limpando a coleção antes para garantir exatamente os registros necessários)
    collection.delete_many({})

    products_list = [
        {"name": "Teclado Mecânico 60%", "area": "Periféricos", "price": 275.00, "active": True, "register_date:": datetime.now()}, 
        {"name": "Mouse Games", "area": "Periféricos", "price": 150.00, "active": True, "register_date:": datetime.now()}, 
        {"name": "Monitor 144hz", "area": "Vídeo", "price": 700.00, "active": False, "register_date:": datetime.now()}, 
        {"name": "Headset USB", "area": "Áudio", "price": 180.00, "active": True, "register_date:": datetime.now()}, 
        {"name": "Webcam Full HD", "area": "Vídeo", "price": 300.00, "active": False, "register_date:": datetime.now()}
    ]

    result = collection.insert_many(products_list)
    print("----- INSERÇÃO -----")
    print("Os registros foram inseridos com sucesso! \nIDs: {}\n".format(result.inserted_ids))

    # listagem
    print("----- LISTAGEM DE REGISTROS -----")
    for doc in collection.find():
        print(doc)

except Exception:
    print("ERRO AO CONECTAR! {}.".format(Exception))