# aluno = "marlon da silva"

from models.connection_options.connection import db_connection_handler
from models.repository.projetos_repository import ProjetosRepository

def run_tests():
    # pegando a conexão e instanciando o repositório
    db = db_connection_handler.get_db_connection()
    repo = ProjetosRepository(db)
    # limpando a collection antes de rodar para não duplicar dados nos testes
    db.get_collection("projetos").delete_many({})


    # inserindo dados personalizados
    meus_projetos = [
        {
            "nome_projeto": "Couple Page Vercel",
            "autor": "Marlon",
            "descricao": "Correção do déficit de um dia no contador e deploy na raiz.",
            "tags": ["projeto_pessoal", "frontend", "vercel"],
            "data_cadastro": "2026-01-15",
            "matricula_relacionada": 2024001
        },
        {
            "nome_projeto": "API FastAPI Rest",
            "autor": "Marlon",
            "descricao": "Backend em Python usando Jinja2 para templates.",
            "tags": ["projeto_pessoal", "backend", "python"],
            "data_cadastro": "2026-03-10",
            "matricula_relacionada": 2024001
        },
        {
            "nome_projeto": "Java OOP Config",
            "autor": "Marlon",
            "descricao": "Configuração JDK 25 e testes de herança.",
            "tags": ["estudos", "java"],
            "data_cadastro": "2026-03-25",
            "matricula_relacionada": 2024001
        }
    ]

    for projeto in meus_projetos:
        repo.insert_document(projeto)

    print("----- DADOS INSERIDOS COM SUCESSO -----\n")

    # executando as buscas
    print("----- TESTE 1: BUSCAR COM FILTRO (tags = projeto_pessoal) -----" )
    resultados_filtro = repo.find_by_tag("projeto_pessoal")
    for resultado in resultados_filtro:
        print("PROJETO ENCONTRADO: {} - AUTOR: {}".format(resultado['nome_projeto'], resultado['autor']))
    print("-" * 30)

    print("----- TESTE 2: BUSCAR COM PROJEÇÃO (apenas nome e data) -----")
    resultados_projecao = repo.find_with_projection()
    for resultado in resultados_projecao:
        print("PROJEÇÃO: {}".format(resultado))
    print("-" * 30)

    print("----- TESTE 3: ORDENAÇÃO E PAGINAÇÃO (Página 1, Limite 2, Recentes 1º) -----")
    resultados_paginados = repo.find_with_pagination_and_sort(page=1, limit_per_page=2)
    for resultado in resultados_paginados:
        print("PAGINADO: {} | CRIADO EM: {}".format(resultado['nome_projeto'], resultado['data_cadastro']))
    print("-" * 30)

if __name__ == "__main__":
    run_tests()

