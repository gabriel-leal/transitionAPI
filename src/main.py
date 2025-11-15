from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from controllers import account, auth, transaction
from database import database
from exceptions import AccountNotFoundError, BusinessError

@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.connect()
    yield
    await database.disconnect()
    
tags_metadata = [
    {
        "name": "auth",
        "description": "Operations related to user authentication.",
    },
    {
        "name": "account",
        "description": "Operations related to account management.",
    },
    {
        "name": "transaction",
        "description": "Operations related to transactions such as deposits and withdrawals.",
    },
]

app = FastAPI(
    title="Transactions API",
    version="1.0.0",
    summary="Mivcroservice to maintain withdrawal and deposit operations from corrent account.",
    description="""
        Transactions API is a microservice designed to handle withdrawal and deposit operations for current accounts.
        It provides endpoints to perform transactions, ensuring secure and efficient management of account balances.
    """,
    openapi_tags=tags_metadata,
    redoc_url=None,
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, tags=["auth"])
app.include_router(account.router, tags=["account"])
app.include_router(transaction.router, tags=["transaction"])

@app.exception_handler(AccountNotFoundError)
async def account_not_found_error_hendler(request: Request, exc: AccountNotFoundError):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"message": str(exc)}
    )
    
@app.exception_handler(BusinessError)
async def business_error_hendler(request: Request, exc: BusinessError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"message": str(exc)}
    )