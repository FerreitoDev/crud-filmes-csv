import csv
import os
from datetime import datetime

ano_atual = datetime.now().year
filmes = []
filmes_csv = "filmes.csv"
titulo = "título"
ano = "ano"
diretor = "diretor"

def menu():
    print("===== MENU FILMES =====")
    print("1 - Adicionar filme")
    print("2 - Listar filmes")
    print("3 - Atualizar filme")
    print("4 - Remover filme")
    print("5 - Sair")

def carregar_filmes():
    if os.path.exists(filmes_csv):
        with open(filmes_csv, "r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                filmes.append(linha)
    else:
        return []
    
def salvar_filmes(filmes):
    with open(filmes_csv, "w", encoding="utf-8", newline="") as arquivo:
        colunas = [titulo, ano, diretor]
        escritor = csv.DictWriter(arquivo, fieldnames=colunas)

        escritor.writeheader()
        escritor.writerows(filmes)

def pegar_texto():
    while True:
        texto = str(input()).strip()
        if not texto:
            print("O campo não pode estar vazio. Tente novamente: ")
            continue
        else:
            return texto
        
def procurar_filme(filmes):
     while True: 
        print("Informe o título do filme:")
        filme_titulo = pegar_texto()
        for i, filme in enumerate(filmes):
            if filme[titulo] == filme_titulo:
                return i
        return -1

        
def pegar_ano_filme(ano_atual):
    while True:
        try:
            ano_filme = int(input())
            if 1888 <= ano_filme <= ano_atual:  # Cinema desde 1888
                return ano_filme
            else:
                print(f"Ano inválido! Digite entre 1888 e {ano_atual}. Tente novamente:")
        except ValueError:
            print("Por favor, digite um ano válido.")


def adicionar_filme(filmes):
    print("Título:")
    filme_titulo = pegar_texto()
    if any(filme[titulo] == filme_titulo for filme in filmes):
        return print("\nO filme já foi cadastrado anteriormente.\n")
    print("Ano:")
    ano_filme = pegar_ano_filme(ano_atual)
    print("Diretor:")
    diretor_filme = pegar_texto()

    novo_filme = {titulo: filme_titulo, ano: ano_filme, diretor: diretor_filme}
    
    print("\nO filme foi cadastrado com sucesso.\n")
    filmes.append(novo_filme)

def listar_filmes(filmes):
    if not filmes:
        print("\nNão a filmes cadastrados\n")
    else:
        for filme in filmes:
            print(f"Título: {filme[titulo]}, Ano: {filme[ano]}, Diretor: {filme[diretor]}")

def atualizar_filme(filmes):
    
    indice = procurar_filme(filmes)
    if indice == -1:
        print("\nFilme não cadastrado ou digitado incorretamente.\n")
    else:
        print("Informe o novo ano:")
        ano_filme = pegar_ano_filme(ano_atual)
        print("Informe o novo diretor:")
        diretor_filme = pegar_texto()
        filmes[indice][ano]= ano_filme
        filmes[indice][diretor] = diretor_filme
        print("\nFilme atualizado com sucesso.\n")

def remover_filme(filmes):
    indice = procurar_filme(filmes)
    if indice == -1:
        print("\nFilme não cadastrado ou digitado incorretamente.\n")
    else:
        filme_removido = filmes.pop(indice)
        print(f'\nO Filme "{filme_removido[titulo]}", foi removido com sucesso\n')

carregar_filmes()
while True:
    menu()
    try:
        opcao = int(input("Escolha: "))
    except ValueError:
        print("\nOpção inválida. Tente novamente.\n")
    
    if opcao == 1:
        print("============ Adicionando Filme ============")
        adicionar_filme(filmes)
        salvar_filmes(filmes)

    elif opcao == 2:
        print("============ Filmes ============")
        listar_filmes(filmes)
    
    elif opcao == 3:
        print("============ Atualizando ============")
        atualizar_filme(filmes)
        salvar_filmes(filmes)
    elif opcao == 4:
        print("============ Removendo Filme ============")
        remover_filme(filmes)
        salvar_filmes(filmes)

    elif opcao == 5:
        print("Encerrando programa...")
        break
    
    else:
        print("\nOpção Inválida. Tente Novamente.\n")