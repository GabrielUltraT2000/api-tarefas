# API de gerenciamento de tarefas

Integrantes: Gabriel [sobrenome] e [nome do outro integrante].

API REST desenvolvida em Python com FastAPI e autenticação JWT. As tarefas são armazenadas em memória e reiniciam com o servidor.

## Executar no Windows

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m uvicorn app:app --reload
```

Endereço: http://127.0.0.1:8000. Documentação interativa: http://127.0.0.1:8000/docs.

## Rotas

| Método | Rota | Autenticação | Resultado |
|---|---|---|---|
| POST | /login | Não | 200 ou 401 |
| GET | /tarefas | Não | 200 |
| POST | /tarefas | Bearer JWT | 201, 400 ou 401 |

No Bruno, crie uma requisição POST para /login com corpo JSON:

```json
{"usuario":"admin","senha":"123456"}
```

Copie o campo token retornado. Para consultar, use GET /tarefas. Para cadastrar, use POST /tarefas, com cabeçalho Authorization: Bearer seguido de um espaço e do token. Corpo JSON:

```json
{"titulo":"Revisar os testes da API"}
```

A senha de demonstração é verificada por hash PBKDF2. O token expira em uma hora e a chave é gerada ao iniciar o servidor. Não use as credenciais de demonstração em produção.

## Testes

```powershell
.venv\Scripts\python.exe -m pytest -v
```

Os seis testes verificam login correto e incorreto, consulta, cadastro sem token, cadastro autenticado e título vazio ou ausente. Tire uma captura da execução no seu computador para entregar.
