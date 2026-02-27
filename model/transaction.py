from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from typing import Optional
from enum import Enum

class ProcessState(Enum):
    CREATED = "CREATED"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"
    SUCCESS = "SUCCESS"

@dataclass
class Transaction:
    idempotency_key: str
    sender_account_id: int
    receiver_account_id: int
    amount: int
    currency: str
    reference_type: str
    reference_id: str
    state: ProcessState = ProcessState.CREATED
    transaction_id: Optional[int] = None
    metadata: Optional[dict] = None
    created_at: datetime = field(default_factory=datetime.now())
    updated_at: datetime = field(default_factory=datetime.now())

    def __post_init__(self):
        if self.amount <= Decimal("0"):
            raise ValueError("Amount must be positive")
