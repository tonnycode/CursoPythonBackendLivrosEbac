from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Tarefa(BaseModel):
    nome: str
    descricao: str
    concluida: bool = False

lista_tarefa = []

@app.post('/tarefas')
def cadastrar_terefa(tarefa: Tarefa):
    for tarefas in lista_tarefa:
        if tarefas.nome == tarefa.nome:
            raise HTTPException(status_code=409, detail='tarefa ja esta na lista')

    lista_tarefa.append(tarefa)
    return {'message':'tarefa adicionada com sucesso'}

@app.get('/tarefas')
def listar_tarefas():
    if not lista_tarefa:
        return {'message':'lista vazia,sem tarefas no momento'}
    else:
        return lista_tarefa

@app.put('/tarefas/{nome}')
def concluir_tarefa(nome: str):
    for tarefa in lista_tarefa:
        if tarefa.nome == nome:
            tarefa.concluida = True
            return {'tarefa concluida com sucesso'}
        
    raise HTTPException(status_code=404, detail='tarefa nao encontrada')

@app.delete('/tarefas/{nome}')
def deletar_tarefa(nome: str):
    for tarefa in lista_tarefa:
        if tarefa.nome == nome:
            lista_tarefa.remove(tarefa)
            return {'message':'terefa deletada com sucesso'}
        
    raise HTTPException(status_code=404, detail='nao existe tarefas na lista')