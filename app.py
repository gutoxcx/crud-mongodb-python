from pymongo import MongoClient
from pymongo.server_api import ServerApi
# 1. Conexão com o MongoDB e seleção do banco e da collection

uri = "mongodb://localhost:27017/"
client = MongoClient(uri, server_api=ServerApi('1')) 
db = client['biblioteca']
collection = db['livros']

# --- MÉTODOS PARA MANIPULAÇÃO DE DADOS ---
def encontrar_livro(query):
    livro = collection.find_one(query)
    if livro:
        print("Livro encontrado:", livro)
    else:
        print("Nenhum livro encontrado com esse critério.")
    return livro

def inserir_livro(documento):
    resultado = collection.insert_one(documento)
    print(f"Livro inserido com sucesso! ID: {resultado.inserted_id}")
    return resultado.inserted_id

def atualizar_livro(filtro_update, dados_update):
    update_query = {"$set": dados_update}
    resultado = collection.update_one(filtro_update, update_query)
    if resultado.modified_count > 0:
        print("Livro atualizado com sucesso!")
    else:
        print("Nenhum livro foi atualizado. Verifique o filtro.")
    return resultado.modified_count

def deletar_livro(filtro_delete):
    resultado = collection.delete_one(filtro_delete)
    if resultado.deleted_count > 0:
        print("Livro deletado com sucesso!")
    else:
        print("Nenhum livro foi deletado. Verifique o filtro.")
    return resultado.deleted_count

#Função da 4ª Questão
def busca_por_genero(genero):
    livros = collection.find(genero)
    contador = 0
    for livro in livros:
        print(f"{livro['titulo']} - {livro['autor']} ({livro['ano_publicacao']})")
        contador += 1
    print(f"Total de livros encontrados: {contador}")
    return contador

def busca_por_autor(autor):
    livros = collection.find(autor)
    contador = 0
    for livro in livros:
        print(f"{livro['titulo']} - {livro['autor']} ({livro['ano_publicacao']})")
        contador += 1
    print(f"Total de livros encontrados: {contador}")
    return contador

# --- EXECUÇÃO E TESTES ---
if __name__ == "__main__":
    # Questão A: Busque o livro com o título "O Hobbit"
    query_busca = {'titulo': 'O Hobbit'}
    encontrar_livro(query_busca)

    # Questão B: Crie um dicionário com dados de um livro de sua preferência e insira-o.
    meu_livro = {
        'titulo': 'Fogo e Sangue',
        'autor': 'George R. R. Martin',
        'ano_publicacao': '1996',
        'genero': 'Fantasia'
    }
    novo_id = inserir_livro(meu_livro)

    # Atualize o gênero do livro "1984" para “Ficção Científica”
    filtro_update = {'titulo': '1984'}
    dados_update = {'genero': 'Ficção Científica'}
    atualizar_livro(filtro_update, dados_update)

    # Delete o livro "A Guerra dos Tronos"
    filtro_delete = {'titulo': 'A Guerra dos Tronos'}
    deletar_livro(filtro_delete)

    # FUNÇÃO DA 4° QUESTÃO - BUSCA POR GENERO
    busca_por_genero({'genero': 'Fantasia'})
    busca_por_autor({'autor': 'J. J. Tolkien'})

    # Fechar a conexão com o MongoDB
    client.close()