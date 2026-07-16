from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Optional
import uvicorn
from mangum import Mangum

app = FastAPI(title="Telegram Bot Manager API")
handler = Mangum(app)

# Modelo para representar um Bot
class BotInfo(BaseModel):
    name: str
    token: str
    status: str = "running"
    endpoint: Optional[str] = None

# Banco de dados em memória para exemplo
running_bots: Dict[str, BotInfo] = {
    "bot_exemplo_1": BotInfo(name="Bot Exemplo 1", token="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11", status="running", endpoint="/webhook/bot1"),
    "bot_exemplo_2": BotInfo(name="Bot Exemplo 2", token="987654:XYZ-JKL9876mnOpqr-stu32V1a9b87cd65", status="stopped", endpoint="/webhook/bot2")
}

@app.get("/")
async def root():
    return {"message": "Telegram Bot Manager API is active"}

@app.get("/bots", response_model=List[BotInfo])
async def get_bots():
    """
    Retorna a lista de todos os bots configurados e seus status.
    """
    return list(running_bots.values())

@app.get("/bots/{bot_name}", response_model=BotInfo)
async def get_bot(bot_name: str):
    """
    Retorna informações de um bot específico.
    """
    if bot_name not in running_bots:
        raise HTTPException(status_code=404, detail="Bot não encontrado")
    return running_bots[bot_name]

@app.post("/bots", response_model=BotInfo)
async def add_bot(bot: BotInfo):
    """
    Adiciona um novo bot à lista de monitoramento.
    """
    if bot.name in running_bots:
        raise HTTPException(status_code=400, detail="Bot já existe")
    running_bots[bot.name] = bot
    return bot

# O Vercel usará o objeto 'app' diretamente. 
# O bloco abaixo é útil apenas para desenvolvimento local.
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
