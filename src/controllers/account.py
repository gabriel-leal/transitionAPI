from fastapi import APIRouter, Depends, status

from schemas.account import AccountIn
from security import login_required
from services.account import AccountService
from services.transaction import TransactionService
from views.account import AccountBase, TransactionOut

router = APIRouter(prefix="/accounts", dependencies=[Depends(login_required)])

account_services = AccountService()
tx_service = TransactionService()

@router.get("/", response_model=list[AccountBase])
async def read_accounts(limit: int, skip: int = 0):
    return await account_services.get_all(limit=limit, skip=skip)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=AccountBase)
async def create_account(account: AccountIn):
    return await account_services.create(account)


@router.get("/{id}/transactions", response_model=list[TransactionOut])
async def read_account_transactions(id: int, limit: int, skip: int = 0):
    return await tx_service.read_all(account_id=id, limit=limit, skip=skip)