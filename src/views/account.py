from pydantic import AwareDatetime, BaseModel, NaiveDatetime, PositiveFloat

class AccountBase(BaseModel):
    id: int
    user_id: int
    balance: float
    create_at: AwareDatetime | NaiveDatetime
    
    
class TransactionOut(BaseModel):
    id: int
    account_id: int
    type: str
    amount: PositiveFloat
    timestamp: AwareDatetime | NaiveDatetime