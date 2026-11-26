# Gerenciamento de Tarefas

Desenvolvido por Lorena Elaro.

## Objetivo

O projeto consiste em uma API que permite realizar login, visualizar tarefas e adicionar novas tarefas com autenticação.

## Tecnologias utilizadas

- Python
- FastAPI
- JWT
- Bruno
- Pytest

## Iniciando o projeto

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m uvicorn app:app --reload
```

Documentação: http://127.0.0.1:8000/docs

## Funcionalidades

| Método | Rota | Função |
|---|---|---|
| POST | /login | Autenticar usuário |
| GET | /tarefas | Listar tarefas |
| POST | /tarefas | Adicionar tarefa |

Para realizar o login, utilize:

- Usuário: admin
- Senha: 123456

Para adicionar uma tarefa, é necessário utilizar o token recebido no login.

## Validação

A API foi desenvolvida para testar credenciais, autenticação e preenchimento do título das tarefas.

Para executar os testes:

```powershell
.venv\Scripts\python.exe -m pytest -v
```

As tarefas são armazenadas em memória, sem utilizar banco de dados.