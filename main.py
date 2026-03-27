from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import math

app = FastAPI(title="Calculadora API UNILAGO")

# Configuração de CORS (Obrigatório para o Exercício 3 funcionar)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelo de dados para receber os números
class OperacaoRequest(BaseModel):
    numero1: float
    numero2: float

# Modelo de resposta
class ResultadoResponse(BaseModel):
    operacao: str
    resultado: float

@app.get("/")
def home():
    return {"mensagem": "API Calculadora Unilago Rodando!", "docs": "/docs"}

@app.post("/somar", response_model=ResultadoResponse)
def somar(dados: OperacaoRequest):
    return ResultadoResponse(operacao="soma", resultado=dados.numero1 + dados.numero2)

@app.post("/subtrair", response_model=ResultadoResponse)
def subtrair(dados: OperacaoRequest):
    return ResultadoResponse(operacao="subtracao", resultado=dados.numero1 - dados.numero2)

@app.post("/multiplicar", response_model=ResultadoResponse)
def multiplicar(dados: OperacaoRequest):
    return ResultadoResponse(operacao="multiplicacao", resultado=dados.numero1 * dados.numero2)

@app.post("/dividir", response_model=ResultadoResponse)
def dividir(dados: OperacaoRequest):
    if dados.numero2 == 0:
        raise HTTPException(status_code=400, detail="Divisao por zero nao permitida!")
    return ResultadoResponse(operacao="divisao", resultado=dados.numero1 / dados.numero2)

@app.post("/potencia", response_model=ResultadoResponse)
def potencia(dados: OperacaoRequest):
    return ResultadoResponse(operacao="potencia", resultado=dados.numero1 ** dados.numero2)

@app.post("/raiz", response_model=ResultadoResponse)
def raiz(dados: OperacaoRequest):
    if dados.numero1 < 0:
        raise HTTPException(status_code=400, detail="Nao existe raiz de numero negativo!")
    return ResultadoResponse(operacao="raiz", resultado=math.sqrt(dados.numero1))