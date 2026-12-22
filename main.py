from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel
from typing import Optional

app = FastAPI() 

meus_livrozinhos = {}

class Livros(BaseModel):
    nome: str
    autor: str
    ano: int

@app.get('/livros')
def get_livros():
    if not meus_livrozinhos:
        return {'message:':'nao existe nenhum livro'}
    else:
        return {'message': meus_livrozinhos}


@app.post('/adiciona')
def post_livros(id: int, livro: Livros):
    if id in meus_livrozinhos:
        raise HTTPException(status_code=400, detail='esse livro ja existe')
    else: 
        meus_livrozinhos[id] = livro.dict()

        return {'message':'livro adcionado com sucesso'}

    
@app.put('/atualiza/{id}')
def put_livros(id: int, livro: Livros):
    if id not in meus_livrozinhos:
        raise HTTPException(status_code=404, detail='esse livro n foi encontrado')
    else:
        meus_livrozinhos[id] = livro.dict()
        return {'message':'as informacoes do seu livro foram atualizadas'}

    
@app.delete('/deletar/{id}')
def delete_livro(id: int):
    if id not in meus_livrozinhos:
        raise HTTPException(status_code=404, detail='esse livro n foi encontrado')
    else:
        del meus_livrozinhos[id] 

        return {'message':'livro deletado com sucesso!!!'}