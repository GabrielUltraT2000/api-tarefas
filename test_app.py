import pytest
from fastapi.testclient import TestClient
from app import app, tarefas

client = TestClient(app)


@pytest.fixture(autouse=True)
def restaurar_tarefas():
    original = [t.copy() for t in tarefas]
    yield
    tarefas[:] = original


def autenticar():
    resposta = client.post('/login', json={'usuario': 'admin', 'senha': '123456'})
    return {'Authorization': 'Bearer ' + resposta.json()['token']}


def test_login_correto():
    resposta = client.post('/login', json={'usuario': 'admin', 'senha': '123456'})
    assert resposta.status_code == 200
    assert resposta.json()['token']


def test_login_incorreto():
    resposta = client.post('/login', json={'usuario': 'admin', 'senha': 'errada'})
    assert resposta.status_code == 401
    assert 'token' not in resposta.json()


def test_consulta_tarefas():
    resposta = client.get('/tarefas')
    assert resposta.status_code == 200
    assert isinstance(resposta.json(), list)


def test_cadastro_sem_token():
    antes = len(tarefas)
    resposta = client.post('/tarefas', json={'titulo': 'Teste'})
    assert resposta.status_code == 401
    assert len(tarefas) == antes


def test_cadastro_com_token():
    antes = len(tarefas)
    resposta = client.post('/tarefas', json={'titulo': 'Revisar API'}, headers=autenticar())
    assert resposta.status_code == 201
    tarefa = resposta.json()
    assert tarefa['titulo'] == 'Revisar API'
    assert tarefa['situacao'] == 'pendente'
    assert len(tarefas) == antes + 1
    assert tarefa in tarefas
    assert len({t['id'] for t in tarefas}) == len(tarefas)


def test_cadastro_titulo_vazio():
    antes = len(tarefas)
    headers = autenticar()
    for dados in ({'titulo': ''}, {'titulo': '   '}, {}):
        resposta = client.post('/tarefas', json=dados, headers=headers)
        assert resposta.status_code == 400
        assert len(tarefas) == antes
