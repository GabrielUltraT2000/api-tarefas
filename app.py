import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import FastAPI, Header, Request
from fastapi.responses import JSONResponse

app = FastAPI(title='API de tarefas')
CHAVE = secrets.token_hex(32)
USUARIO = 'admin'
SALT = bytes.fromhex('edc46f91e202fa11bd9012ac44ee341a')
SENHA_HASH = bytes.fromhex('a96a0a7031e7d25d488fbbc9fc75ac2b556c5c91ce4e8eacb44739af63914a94')
tarefas = [{'id': 1, 'titulo': 'Estudar Python', 'situacao': 'pendente'}]


def erro(status, mensagem):
    return JSONResponse(status_code=status, content={'erro': mensagem})


async def dados_json(request):
    try:
        dados = await request.json()
        return dados if isinstance(dados, dict) else {}
    except ValueError:
        return {}


@app.post('/login')
async def login(request: Request):
    dados = await dados_json(request)
    senha = dados.get('senha')
    if dados.get('usuario') != USUARIO or not isinstance(senha, str):
        return erro(401, 'Credenciais incorretas')
    recebido = hashlib.pbkdf2_hmac('sha256', senha.encode(), SALT, 600000)
    if not hmac.compare_digest(recebido, SENHA_HASH):
        return erro(401, 'Credenciais incorretas')
    token = jwt.encode({'sub': USUARIO, 'exp': datetime.now(timezone.utc) + timedelta(hours=1)}, CHAVE, algorithm='HS256')
    return {'token': token}


@app.get('/tarefas')
def consultar():
    return tarefas


@app.post('/tarefas', status_code=201)
async def cadastrar(request: Request, authorization: str = Header(default='')):
    partes = authorization.split()
    if len(partes) != 2 or partes[0].lower() != 'bearer':
        return erro(401, 'Token obrigatorio')
    try:
        dados_token = jwt.decode(partes[1], CHAVE, algorithms=['HS256'], options={'require': ['exp', 'sub']})
        if dados_token['sub'] != USUARIO:
            
            return erro(401, 'Token invalido')
    except jwt.InvalidTokenError:
        return erro(401, 'Token invalido')
    dados = await dados_json(request)
    titulo = dados.get('titulo')
    if not isinstance(titulo, str) or not titulo.strip():
        return erro(400, 'Titulo obrigatorio')
    tarefa = {'id': max((t['id'] for t in tarefas), default=0) + 1, 'titulo': titulo.strip(), 'situacao': 'pendente'}
    tarefas.append(tarefa)
    return tarefa
