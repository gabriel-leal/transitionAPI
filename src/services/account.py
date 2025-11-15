from databases.interfaces import Record

from database import database
from models.account import account
from schemas.account import AccountIn

class AccountService:
    async def read_all(self, limit: int, skip: int = 0) -> list[Record]:
        query = account.select().limit(limit).offset(skip)
        return await database.fetch_all(query)
    
    async def create(self, account: AccountIn):
        command = account.insert().values(user_id=account.user_id, balance=account.balance)
        account_id = await database.execute(command)
        
        query = account.select().where(account.c.id == account_id)
        return await database.fetch_one(query)