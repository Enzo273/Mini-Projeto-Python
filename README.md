# Gerenciador de Livros com IA

Programa de terminal em Python para organizar seus livros e receber
recomendações de uma IA (Gemini) com base no que você já leu.

## Funcionalidades

- **Recomendação por IA:** sugere 3 livros e permite adicionar um à sua lista
- Cadastrar, listar e remover livros
- Buscar por título ou autor
- Marcar como lido
- Estatísticas: total, lidos, não lidos e quantidade por gênero

## Como rodar

1. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
2. Crie uma chave gratuita em https://aistudio.google.com
3. Crie um arquivo `.env` na pasta do projeto:
   ```
   GEMINI_API_KEY=sua-chave-aqui
   ```
4. Execute:
   ```
   python main.py
   ```

## Decisões do projeto

- **Resposta da IA em JSON:** ...
- **Checagem de livro repetido no código:** ...
- **Tratamento de erros da IA:** ...

## Tecnologias

Python, API do Gemini, JSON