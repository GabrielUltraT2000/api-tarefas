# API de Tarefas

Aluno: Gabriel Dantas

## Sobre o projeto

API criada em Python utilizando FastAPI para consultar e cadastrar tarefas. O cadastro é protegido por autenticação JWT.

## Como executar

No terminal do VS Code, execute:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m uvicorn app:app --reload
```

Acesse: http://127.0.0.1:8000/docs

## Rotas da API

- POST /login: realiza o login e gera um token.
- GET /tarefas: mostra as tarefas cadastradas.
- POST /tarefas: cadastra uma nova tarefa utilizando o token.

## Login para teste

Usuario: admin
Senha: 123456

Os testes das requisições foram realizados utilizando o Bruno.

## Testes automatizados

```powershell
.venv\Scripts\python.exe -m pytest -v
```

Foram realizados seis testes para verificar o funcionamento da API, incluindo situações de sucesso e erro.