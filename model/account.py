from dataclasses import dataclass
from typing import Optional
from enum import Enum

class AccountStatus(Enum):
    ACTIVE = "ACTIVE"
    FROZEN = "FROZEN"
    CLOSED = "CLOSED"

@dataclass
class Account:
    user_id: int
    status: AccountStatus
    currency: str
    account_id: Optional[int] = None

    def __post_init__(self) : 
        if isinstance(self.status, str): 
            try:
                self.status = AccountStatus(self.status)
            except:
                raise ValueError(f"Invalid Account Status Passed: {self.status}") 
        
        if not isinstance(self.status, AccountStatus) :
            raise ValueError(f"status must be enum from AccountStatus")  