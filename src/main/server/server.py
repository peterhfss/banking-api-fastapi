from fastapi import FastAPI
from src.main.routes.accounts_routes import accounts_routes

app = FastAPI()

app.include_router(accounts_routes)
