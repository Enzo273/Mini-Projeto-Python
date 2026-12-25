from google import genai
from google.genai import types, errors
from arquivo import salvar

MODELO = "gemini-3.5-flash-lite"

def conversar(livros):
    def marcar_lido(titulo: str) -> str:
        """Marca um livro da lista do usuário como lido."""
        for livro in livros:
            if livro["Livro"].lower() == titulo.lower():
                livro["Lido"] = True
                salvar(livros)
                return f"{livro['Livro']} marcado como lido"

        return "Livro não encontrado"


    def listar_livros() -> str:
        """Mostra todos os livros da lista do usuário e se já foram lidos."""
        texto = ""
        for livro in livros:
            if livro["Lido"]:
                situacao = "lido"
            else:
                situacao = "Não lido"
            texto += f"- {livro["Livro"]} {livro["Autor"]} {livro["Ano"]} {livro["Genero"]} ({situacao})\n"
        return texto

    def adicionar_livro(titulo: str, autor: str, ano: int, genero: str) -> str:
        """Adiciona um livro novo na lista do usuário, como não lido."""
        for livro in livros:
            if livro["Livro"].lower() == titulo.lower():
                    return f"Esse livro já está na lista"    # avisa que já está na lista

        livros.append({"Livro": titulo, "Autor": autor, "Ano": ano, "Genero": genero, "Lido": False})
        salvar(livros)
        return f"{titulo} adicionado à lista"

    def remover_livro(titulo: str) -> str:
            """Remove um livro da lista do usuário."""
            for pessoa in livros:
                if pessoa["Livro"].lower() == titulo.lower():
                    certeza = input(f"Remover {pessoa['Livro']}? [S/N] ").strip().lower()
                    if certeza != "s":
                        return "O usuário cancelou a remoção"
                    livros.remove(pessoa)
                    salvar(livros)
                    return f"{pessoa['Livro']} foi removido"
                
            return "Livro não encontrado"

    funcoes = {
    "marcar_lido": marcar_lido,
    "listar_livros": listar_livros,
    "adicionar_livro": adicionar_livro,
    "remover_livro": remover_livro,
    }

    config = {
        "system_instruction": "Você é o assistente de um gerenciador de livros. Responda em português, em texto simples, sem Markdown. Só ofereça o que suas ferramentas fazem.",
        "tools": [marcar_lido, listar_livros, adicionar_livro, remover_livro],
        "automatic_function_calling": {"disable": True},
    }

    try:
        client = genai.Client()
    except Exception:
        print("Chave da IA não encontrada. Confira o arquivo .env.")
        return
    mensagens = []
    while True:
        pergunta = input("Converse com o assistante de IA(Digite 'sair' para SAIR): ")
        if pergunta.lower() == "sair":
            break
        mensagens.append({"role": "user", "parts": [{"text": pergunta}]})

        try:

            response = client.models.generate_content(
                model=MODELO, contents=mensagens, config=config
            )

            rodadas = 0
            while response.function_calls and rodadas < 5:
                rodadas += 1
                mensagens.append(response.candidates[0].content)

                resultados = []
                for chamada in response.function_calls:
                    print("[ferramenta]", chamada.name, chamada.args)
                    resultado = funcoes[chamada.name](**(chamada.args or {}))
                    resultados.append(
                        types.Part.from_function_response(
                            name=chamada.name, response={"result": resultado}
                        )
                    )
                mensagens.append({"role": "user", "parts": resultados})

                response = client.models.generate_content(
                    model=MODELO, contents=mensagens, config=config
                )
        except errors.APIError as erro:
            if erro.code == 429:
                print("Limite da IA atingido. Tente mais tarde.")
            else:
                print("A IA está com problema. Tente de novo.")
            return
        except Exception:
            print("Não consegui falar com a IA. Confira sua internet.")
            return
        
        if response.function_calls:
            print("IA: não consegui terminar, tente pedir de outro jeito.")
        else:
            print("IA:", response.text)
            mensagens.append(response.candidates[0].content)