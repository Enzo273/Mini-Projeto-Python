import json
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()


livros_cadastrados = dict()
livros_cadastrados_salvados = list()


ARQUIVO = "livros.json"

def carregar():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    return []


def salvar(livros_cadastrados_salvados ):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(livros_cadastrados_salvados , arquivo, indent=4, ensure_ascii=False)




def Pergunta():
    pergunta = ""
    while not pergunta == "s" or not pergunta == "n":
            pergunta = input("Desejas continuar navegando?[S/N]").lower()
            if pergunta == "n":
                print("VOLTE SEMPRE!!!!!!!!!")
                exit()
            if pergunta == "s":
                break

def menu():
    print("""
 
=== GERENCIADOR DE LIVROS === 

1 - Cadastrar Livros
2 - Listar Livros
3 - Buscar Livros
4 - Marcar Como lido
5 - Remover livro
6 - Estatísticas
7 - Recomendação
0 - Sair


""")



def Cadastrar(livros_cadastrados_salvados ):

    print("""
Cadastre Um Livro
""")
    while True:
        try:
            livro = input("Escreva o nome do livro: ")
            autor = input("Escreva o nome do autor: ")
            ano = input("Escreva o ano de lançamento: ")
            if not ano.isdigit():
                        print("Isso não é um digito, por favor tente novamente!")
                        break
            if len(ano) > 5 or len(ano) < 4:
                    print("Quantidade de caracteres do ano maior ou menor que o esperado, TENTE NOVAMENTE! ")
                    break
            
            genero = input("Digite o genero do livro: ")
        except:
            print("Ops!, Ocorreu alguma Digitação de valores errado acima!, tente novamente")
        
            
        else:
            livros_cadastrados["Livro"] = livro.lower().capitalize()
            livros_cadastrados["Autor"] = autor.lower().capitalize()
            livros_cadastrados["Ano"] = ano
            livros_cadastrados["Genero"] = genero
            livros_cadastrados["Lido"] = False

            livros_cadastrados_salvados.append(livros_cadastrados.copy())
            print("LIVRO CADASTRADO COM SUCESSO!!!!!!!")
            salvar(livros_cadastrados_salvados)
            break
        
        

def Listar(livros_cadastrados_salvados):
    print("""

Seus Livros listados:

""")
    for individuos in livros_cadastrados_salvados:
        print(f"""
Livro  Autor   Ano   Genero   Lido
{individuos["Livro"]} {individuos["Autor"]} {individuos["Ano"]} {individuos["Genero"]} {individuos["Lido"]}
""")
  

def Buscar(livros_cadastrados_salvados ):
    titulo_autor = input("Digite o nome do livro ou autor?: ").lower().capitalize()
    for  pessoa in livros_cadastrados_salvados:
        if pessoa["Livro"] !=  titulo_autor and pessoa["Autor"] != titulo_autor:
            continue

    print(f"""

{pessoa["Livro"]} {pessoa["Autor"]} {pessoa["Ano"]} {pessoa["Genero"]} {pessoa["Lido"]}

""", )

def MarcaLido(livros_cadastrados_salvados ):
    procurar = input("Digite um livro que deseja marcar como lido: ").lower().capitalize()

    for pessoa in livros_cadastrados_salvados:
        if pessoa["Livro"] != procurar and pessoa["Autor"] != procurar:
            continue

        pessoa["Lido"] = True
        print(pessoa)
        salvar(pessoa)

def RemoverLivro(livros_cadastrados_salvados ):
    remover = input("Digite um livro que desejas remover: ").lower().capitalize()

    for pessoa in livros_cadastrados_salvados:
        if pessoa["Livro"] != remover:
            continue

        livros_cadastrados_salvados.remove(pessoa)
        print("Livro Removido!!")
        salvar(pessoa)

def Estatistica(livros_cadastrados_salvados):
    lido_contagem = 0
    naolido_contagem = 0
    contagem = dict()
    for pessoa in livros_cadastrados_salvados:
        if pessoa["Lido"] == True:
            lido_contagem += 1
        else:
            naolido_contagem += 1

    aproveitamento = lido_contagem / len(livros_cadastrados_salvados) * 100


    print(f"""

=== ESTATÍSTICA === 

Total de livros:{len(livros_cadastrados_salvados)}
Lidos: {lido_contagem}
Não Lidos: {naolido_contagem}
Progresso: {aproveitamento}%



""")
    print("GENEROS LISTADOS:")
    for livro in livros_cadastrados_salvados:
            genero = livro["Genero"]
    
            if genero in contagem:
                contagem[genero] += 1
            else:
                contagem[genero] = 1
    for k, v in contagem.items():
        print(f"""
    {k} : {v}
    """)
def recomendação(livros_cadastrados_salvados):
    texto = ""

    for livro in livros_cadastrados_salvados:
        if livro["Lido"] == True:
            texto += f" Os seus livros lidos: Livro: {livro["Livro"]}, Autor: {livro["Autor"]}, Genero: {livro["Genero"]}"

    resposta = f"Li estes livros:\n{texto}\nRecomende 3 livros que não estejam nessa lista. Responda em texto simples, sem Markdown. Para cada livro, use uma linha com título, autor e gênero, e outra com o motivo."

    for pedaco in client.models.generate_content_stream(
        model="gemini-3.5-flash",
        contents= resposta,
    
    ):
            if pedaco.text:
                print(pedaco.text, end="", flush=True)
                resposta += pedaco.text
    print()


    
    

    
        
        
     

    

               
    
    



    

    