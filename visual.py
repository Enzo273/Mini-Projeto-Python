LARGURA = 88


def titulo(texto):
    print()
    print("=" * LARGURA)
    print(texto.center(LARGURA))
    print("=" * LARGURA)


def cortar(texto, tamanho):
    texto = str(texto)
    if len(texto) > tamanho:
        return texto[:tamanho - 3] + "..."
    return texto


def mostrar_livros(livros):
    if not livros:
        print("Nenhum livro encontrado.")
        return

    print(f"{'Nº':<4}{'Livro':<32}{'Autor':<22}{'Ano':<6}{'Gênero':<18}{'Lido'}")
    print("-" * LARGURA)
    for numero, livro in enumerate(livros, start=1):
        lido = "Sim" if livro["Lido"] else "Não"
        print(
            f"{numero:<4}"
            f"{cortar(livro['Livro'], 30):<32}"
            f"{cortar(livro['Autor'], 20):<22}"
            f"{livro['Ano']:<6}"
            f"{cortar(livro['Genero'], 16):<18}"
            f"{lido}"
        )