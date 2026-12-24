import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors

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
            texto += f" Os seus livros lidos: Livro: {livro["Livro"]}, Autor: {livro["Autor"]}, Genero: {livro["Genero"]}\n"

    ja_tenho = ""
    for livro in livros_cadastrados_salvados:
        if not livro["Lido"]:
            ja_tenho += f"- {livro['Livro']}\n"

    resposta = f"Li estes livros:\n{texto}\nRecomende 3 livros que não estejam nessa lista. Responda com uma lista JSON. Cada item deve ter: Livro, Autor, Ano, Genero. Também já tenho estes, não recomende:\n{ja_tenho}"
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents= resposta,
            config={"response_mime_type": "application/json"},
        
        )
        recomendados = json.loads(response.text)
    except errors.APIError as erro:
        if erro.code == 429:
            print("Limite diário da IA atingido. Tente mais tarde.")
        else:
            print("A IA está com problema. Tente de novo.")
        return
    except json.JSONDecodeError:
        print("A IA respondeu num formato inválido. Tente de novo.")
        return
    except Exception:
        print("Não consegui falar com a IA. Confira sua internet.")
        return

    for r, l in enumerate(recomendados, start=1):
        print(f"{r} - {l['Livro']}, de {l['Autor']} ({l['Ano']})")
    while True:
        try:
            escolher_livro = int(input("Digite o numero qual quer escolher(Caso digite 0, você não escolhe nenhum): "))
        except ValueError:
            print("O valor digitado foi Invalido!, tente novamente")
        else:
            if escolher_livro == 0:
                break
            elif 1 <= escolher_livro <= len(recomendados):
                novo = recomendados[escolher_livro - 1]

                repetido = False
                for livro in livros_cadastrados_salvados:
                    if livro["Livro"].lower() == novo["Livro"].lower():
                        repetido = True

                if repetido:
                    print("Esse livro já está na sua lista!")
                else:
                    novo["Lido"] = False
                    livros_cadastrados_salvados.append(novo)
                    salvar(livros_cadastrados_salvados)
                    print("LIVRO ADICIONADO COM SUCESSO!")
                    break
            else:
                print("Esse número não existe, tente novamente")


    



    
    

    
        
        
     

    

               
    
    



    

    