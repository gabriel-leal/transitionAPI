from databases.interfaces import Record

from database import database
from exceptions import AccountNotFoundError, BusinessError
from models.account import account
from models.transaction import TransactionType, transaction
from schemas.transaction import TransactionIn

class TransactionService:
    async def read_all(self, account_id: int, limit: int, skip: int) -> list[Record]:
        query = (transaction.select().where(transaction.c.account_id == account_id).limit(limit).offset(skip))
        return await database.fetch_all(query)
    
    @database.transaction()
    async def create(self, tx_in: TransactionIn) -> Record:
        query = account.select().where(account.c.id == tx_in.account_id)
        account = await database.fetch_one(query)
        if not account:
            raise AccountNotFoundError
        
        if transaction.type == TransactionType.WITHDRAWAL:
            balance = float(account.balance) - transaction.amount
            if balance < 0:
                raise BusinessError("Operation not carried out due to lack of balance")
        else:
            balance = float(account.balance) + transaction.amount
            
        transaction_id = await self.__register_transaction(tx_in)
        
        await self.__update_account_balance(tx_in.account_id, balance)
        
        query = transaction.select().where(transaction.c.id == transaction_id)
        return await database.fetch_one(query)
    
    async def __update_account_balance(self, account_id: int, balance: float) -> None:
        command = account.update().where(account.c.id == account_id).values(balance=balance)
        await database.execute(command)
        
    async def __register_transaction(self, tx_in: TransactionIn) -> int:
        command = transaction.insert().values(
            account_id=tx_in.account_id,
            type=tx_in.type,
            amount=tx_in.amount,
        )
        return await database.execute(command)
    