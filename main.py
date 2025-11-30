from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from typing import List
from models import ClientRequest, ClientResponse, ErrorMessage
from queue_service import queue_service

app = FastAPI(
    title="API de Fila de Atendimento",
    description="API para gerenciamento de fila de atendimento presencial em totem",
    version="1.0.0"
)


@app.get(
    "/fila",
    response_model=List[ClientResponse],
    status_code=status.HTTP_200_OK,
    summary="Listar todos os clientes na fila",
    description="Retorna a lista de todos os clientes não atendidos na fila, com posição, nome e data de chegada. Retorna lista vazia se não houver clientes."
)
async def list_queue():
    clients = queue_service.list_queue()
    return clients


@app.get(
    "/fila/{id}",
    response_model=ClientResponse,
    status_code=status.HTTP_200_OK,
    summary="Obter cliente por ID",
    description="Retorna os dados do cliente com o ID especificado. O ID é um identificador único que não muda."
)
async def get_client_by_id(id: int):
    client = queue_service.get_client_by_id(id)
    
    if client is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Não existe cliente com ID {id} na fila"
        )
    
    return client


@app.post(
    "/fila",
    response_model=ClientResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Adicionar cliente na fila",
    description="Adiciona um novo cliente na fila. Clientes prioritários (P) são inseridos antes de clientes normais (N)."
)
async def add_client(client: ClientRequest):
    new_client = queue_service.add_client(client)
    return new_client


@app.put(
    "/fila",
    status_code=status.HTTP_200_OK,
    summary="Chamar próximo cliente",
    description="Atualiza a posição de cada pessoa na fila (-1). O cliente na posição 1 é marcado como atendido."
)
async def call_next():
    queue_service.call_next()
    return {"mensagem": "Próximo cliente chamado com sucesso"}


@app.delete(
    "/fila/{id}",
    status_code=status.HTTP_200_OK,
    summary="Remover cliente da fila",
    description="Remove o cliente com o ID especificado e atualiza as posições dos demais. O ID é um identificador único que não muda."
)
async def remove_client(id: int):
    removed = queue_service.remove_client_by_id(id)
    
    if not removed:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Não existe cliente com ID {id} na fila"
        )
    
    return {"mensagem": f"Cliente com ID {id} removido com sucesso"}


@app.get("/", tags=["Root"])
async def root():
    return {
        "mensagem": "API de Fila de Atendimento",
        "versao": "1.0.0",
        "documentacao": "/docs"
    }
