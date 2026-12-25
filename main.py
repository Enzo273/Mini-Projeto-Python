import arquivo
import os
import time
import assistente

livros_cadastrados_salvados  = arquivo.carregar()

while True:
    os.system("cls")
    arquivo.menu()
   
    try:
        escolha = int(input("Qual Você escolhe: "))
    except:
        os.system("cls")
        print("DIGITE UM DOS NUMEROS ")
        time.sleep(2)
    else:
        if escolha == 1:
            os.system("cls")
            arquivo.Cadastrar(livros_cadastrados_salvados)
            time.sleep(2)
        elif escolha == 2:
            os.system("cls")
            arquivo.Listar(livros_cadastrados_salvados)
            arquivo.Pergunta()
        elif escolha == 3:
            arquivo.Buscar(livros_cadastrados_salvados)
            arquivo.Pergunta()
        elif escolha == 4:
            arquivo.MarcaLido(livros_cadastrados_salvados)
            arquivo.Pergunta()
        elif escolha == 5:
            arquivo.RemoverLivro(livros_cadastrados_salvados)
            arquivo.Pergunta()
        elif escolha == 6:
            arquivo.Estatistica(livros_cadastrados_salvados)
            arquivo.Pergunta()
        elif escolha == 7:
            arquivo.recomendação(livros_cadastrados_salvados)
            arquivo.Pergunta()
        elif escolha == 8:
            assistente.conversar(livros_cadastrados_salvados)
        elif escolha == 0:
            break
        else:
            os.system("cls")
            print("DIGITE UM DOS NUMEROS ")
            time.sleep(2)
        

            
