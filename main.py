from fastapi import FastAPI, HTTPException 

app = FastAPI() 

meus_livros = []

@app.get('/livros')
def get_livros():
    if not meus_livros:
        return {'message:':'nao existe nenhum livro'}
    else:
        return {'message': meus_livros}

@app.post('/adciona')
def post_livros(id: int, nome: str, autor: str, ano: int):
    if id in meus_livros:
        raise HTTPException(status_code=400, detail='esse livro ja existe')
    else: 
        meus_livros[id]  = {
            'nome': nome, 
            'autor': autor,
            'ano': ano
        }
        return {'message':'livro adcionado com sucesso'}
@app.put('/atualiza/{id}')
def put_livros(id: int, nome: str, autor, str, ano: str):
    meus_livrozinhos = meus_livros.get(id)
    if id not in meus_livrozinhos:
        raise HTTPException(status_code=404, detail='esse livro n foi encontrado')
    else:
        if nome:
            meus_livrozinhos["nome"] = nome
        if autor:
            meus_livrozinhos["autor"] = autor
        if ano:
            meus_livrozinhos["ano"] = ano

        return {'message':'as informacoes do seu livro foram atualizadas'}

@app.delete('/deletar{id}')
def delete_livro(id: int):
    if id not in meus_livros:
        raise HTTPException(status_code=404, detail='esse livro n foi encontrado')
    else:
        del meus_livros[id] 

        return {'message':'livro deletado com sucesso!!!'}