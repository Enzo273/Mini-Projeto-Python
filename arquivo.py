import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors
from visual import titulo, mostrar_livros

load_dotenv()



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
    titulo("GERENCIADOR DE LIVROS")
    print("""
  1 - Cadastrar livro
  2 - Listar livros
  3 - Buscar livro
  4 - Marcar como lido
  5 - Remover livro
  6 - Estatísticas
  7 - Recomendação da IA
  8 - Conversar com o assistente
  0 - Sair
""")



def Cadastrar(livros_cadastrados_salvados ):

    titulo("CADASTRAR LIVRO")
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
    titulo("SEUS LIVROS")
    mostrar_livros(livros_cadastrados_salvados)
  

def Buscar(livros_cadastrados_salvados ):
    encontrados = []
    titulo_autor = input("Digite o nome do livro ou autor?: ").lower()
    for  pessoa in livros_cadastrados_salvados:
        if titulo_autor in  pessoa["Livro"].lower() or titulo_autor  in pessoa["Autor"].lower():
            encontrados.append(pessoa)
        else:
            continue

    titulo("RESULTADO DA BUSCA")
    mostrar_livros(encontrados)

def MarcaLido(livros_cadastrados_salvados ):
    procurar = input("Digite um livro que deseja marcar como lido: ").lower()

    for pessoa in livros_cadastrados_salvados:
        if pessoa["Livro"].lower() == procurar:
            pessoa["Lido"] = True
            salvar(livros_cadastrados_salvados)
            print(f"\"{pessoa['Livro']}\" marcado como lido!")
            return

    print("Livro não encontrado, tente novamente!")


def RemoverLivro(livros_cadastrados_salvados):
    remover = input("Digite um livro que desejas remover: ").lower()

    for pessoa in livros_cadastrados_salvados:
        if pessoa["Livro"].lower() == remover:
            livros_cadastrados_salvados.remove(pessoa)
            print("Livro Removido!!")
            salvar(livros_cadastrados_salvados)
            return

    print("Livro não encontrado, tente novamente!")


def Estatistica(livros_cadastrados_salvados):
    lido_contagem = 0
    naolido_contagem = 0
    contagem = dict()

    if not livros_cadastrados_salvados:
        print("Nenhum livro cadastrado.")
        return
    
    for pessoa in livros_cadastrados_salvados:
        if pessoa["Lido"] == True:
            lido_contagem += 1
        else:
            naolido_contagem += 1

    aproveitamento = lido_contagem / len(livros_cadastrados_salvados) * 100


    titulo("ESTATÍSTICAS")
    print(f"Total de livros: {len(livros_cadastrados_salvados)}")
    print(f"Lidos:           {lido_contagem}")
    print(f"Não lidos:       {naolido_contagem}")
    print(f"Progresso:       {aproveitamento:.1f}%")
    print("\nLivros por gênero:")
    for livro in livros_cadastrados_salvados:
            genero = livro["Genero"]
    
            if genero in contagem:
                contagem[genero] += 1
            else:
                contagem[genero] = 1
    for k, v in contagem.items():
        print(f"  {k}: {v}")

def recomendação(livros_cadastrados_salvados):
    texto = ""

    for livro in livros_cadastrados_salvados:
        if livro["Lido"] == True:
            texto += f" Os seus livros lidos: Livro: {livro["Livro"]}, Autor: {livro["Autor"]}, Genero: {livro["Genero"]}\n"

    ja_tenho = ""
    for livro in livros_cadastrados_salvados:
        if not livro["Lido"]:
            ja_tenho += f"- {livro['Livro']}\n"

    resposta = f"Li estes livros:\n{texto}\nRecomende 3 livros que não estejam nessa lista. Responda com uma lista JSON. Cada item deve ter: Livro, Autor, Ano, Genero. Também já tenho estes, não recomende:\n{ja_tenho}."
    try:
        client = genai.Client()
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

    titulo("RECOMENDAÇÕES DA IA")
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