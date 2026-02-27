from datetime import datetime
from dataclasses import dataclass, field
from typing import Optional
from decimal import Decimal
from enum import Enum

class TransferType(Enum): 
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"

@dataclass
class Ledger:
    account_id: int
    transaction_id: int
    amount: int
    type: TransferType
    ledger_id: Optional[int] = None
    balance_after: Optional[Decimal] = None
    created_at: datetime = field(default_factory=datetime.now())

    def __post_init__(self):
        if isinstance(self.type, str) : 
            try:
                self.type = TransferType(self.type)
            except:
                raise ValueError("Wrong Transfer Type Passed") 
        if not isinstance(self.type, TransferType):
            raise ValueError("type of transfer should be from TransferType enum")