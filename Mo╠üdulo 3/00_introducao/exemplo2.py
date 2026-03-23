from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel, Field

app = FastAPI(title="Conta Bancaria - Conta Corrente")

db_clientes = {
    "Joao": 0,
    "Maria": 0,
    "Pedro": 0,
}

class Movimentacao(BaseModel):
    cliente: str = Field(..., description="Nome do cliente")
    valor: float = Field(..., gt=0, description="Valor do movimento")

@app.get("/")
def read_root():
    return{"menssage": "Conta Bancaria - Conta Corrente"}

@app.post("/saldo")
def saldo(cliente: str):
    return{"message": f"Saldo do cliente {cliente} é {db_clientes [cliente]}"}

@app.post("/saque")
def saque(movimentacao: Movimentacao):
    db_clientes[movimentacao.cliente] -= movimentacao.valor
    return {"message": {"cliente": movimentacao.cliente, "valor_movimentacao": -movimentacao.valor, "saldo": db_clientes[movimentacao.cliente]}}

@app.post("/deposito")
def deposito(movimentacao: Movimentacao):
    db_clientes[movimentacao.cliente] += movimentacao.valor
    return {"message": {"cliente": movimentacao.cliente, "valor_movimentacao": movimentacao.valor, "saldo": db_clientes[movimentacao.cliente]}}

if __name__ =="__main__":
    uvicorn.run("exemplo2:app", host="0.0.0.0", port=8000, reload=True)