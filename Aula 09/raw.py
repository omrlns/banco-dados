# aluno = "marlon da silva"

from models.connection_options.connection import db_connection_handler
from models.repository.projetos_repository import ProjetosRepository

def run_tests():
    db = db_connection_handler.get_db_connection()
    repo = ProjetosRepository(db)
    
    # limpando a collection antes de rodar os testes da Aula 09
    db.get_collection("projetos").delete_many({})

    # inserindo dados personalizados para teste
    meus_projetos = [
        {
            "nome_projeto": "Página Marlon e Taíse",
            "autor": "Marlon da Silva",
            "descricao": "Página de casal com contador iniciando em 05/10.",
            "status": "Em andamento",
            "matricula_relacionada": 2024001
        },
        {
            "nome_projeto": "API FastAPI Rest",
            "autor": "Marlon da Silva",
            "descricao": "Backend em Python utilizando o padrão Repository.",
            "status": "Em andamento",
            "matricula_relacionada": 2024001
        },
        {
            "nome_projeto": "Projeto Descartável",
            "autor": "Marlon da Silva",
            "descricao": "Este projeto será deletado no teste.",
            "status": "Cancelado",
            "matricula_relacionada": 2024001
        }
    ]

    for projeto in meus_projetos:
        repo.insert_document(projeto)

    print("----- DADOS PREPARADOS COM SUCESSO -----\n")

    # teste de update/edição
    print("----- TESTE 1: UPDATE (alterando status da API) -----")
    filtro_update = {"nome_projeto": "API FastAPI Rest"}
    novos_dados = {"status": "Finalizado com Sucesso!"}
    
    modificados = repo.update_document(filtro_update, novos_dados)
    print("DOCUMENTOS MODIFICADOS: {}".format(modificados))
    
    # buscando para confirmar a alteração visualmente no terminal
    projeto_atualizado = repo.find_by_tag("API FastAPI Rest") # reaproveitando o método se buscar por nome
    resultado_busca = db.get_collection("projetos").find_one(filtro_update)
    print("NOVO STATUS NO BANCO: {}".format(resultado_busca['status']))
    print("-" * 30)

    # teste de delete/exclusão
    print("----- TESTE 2: DELETE (removendo projeto cancelado) -----")
    filtro_delete = {"nome_projeto": "Projeto Descartável"}
    deletados = repo.delete_document(filtro_delete)
    print("DOCUMENTOS DELETADOS: {}".format(deletados))
    
    # confirmando que foi apagado
    verificacao = db.get_collection("projetos").find_one(filtro_delete)
    if verificacao is None:
        print("CONFIRMAÇÃO: O documento não existe mais no banco!")
    print("-" * 30)

if __name__ == "__main__":
    run_tests()