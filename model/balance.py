from dataclasses import dataclass

@dataclass
class Balance:
    balance_id: int 
    account_id: int 
    version: int 
    amount: int
    