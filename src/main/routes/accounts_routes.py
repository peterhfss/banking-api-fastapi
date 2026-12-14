from fastapi import APIRouter
from fastapi.responses import JSONResponse

accounts_routes = APIRouter(tags=["Contas"])


@accounts_routes.post("/accounts")
async def criar_conta():
    return JSONResponse(content={"Olá": "Mundo"}, status_code=200)
