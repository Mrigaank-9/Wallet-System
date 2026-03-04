from dataclasses import dataclass
from typing import Optional

@dataclass
class AccountNumber: 
    id: Optional[int] = None
    currency: str 