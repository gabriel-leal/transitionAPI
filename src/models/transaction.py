import sqlalchemy as sa
from sqlalchemy import Enum as SAEnum
from enum import Enum  # Enum correto do Python!
from database import metadata


class TransactionType(str, Enum):
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"


transaction = sa.Table(
    "transactions",
    metadata,
    sa.Column("id", sa.Integer, primary_key=True),
    sa.Column("account_id", sa.Integer, nullable=False, index=True),
    sa.Column("type", SAEnum(TransactionType, name="transaction_type"), nullable=False),
    sa.Column("amount", sa.Numeric(12, 2), nullable=False),
    sa.Column("timestamp", sa.TIMESTAMP(timezone=True), server_default=sa.func.now())
)
