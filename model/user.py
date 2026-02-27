from typing import Optional
from dataclasses import dataclass

@dataclass
class User:
    username: str 
    password_hash: str 
    email: str 
    first_name: str
    last_name: str
    user_id: Optional[str]=None
    address: Optional[str] = None
    