import uuid
from pydantic import BaseModel
from typing import Optional

from model.account import AccountStatus

class AddAccountRequest(BaseModel):
    currency: str 
    
class AddAccountResponse(BaseModel):
    account_number: str 
    currency: str 
    status: str 
    message: Optional[str] = "Account Created"
    
    model_config = {
        "from_attributes": True,
        "extra": "ignore",
    }
    
class GetAccountByAccountNameRequest(BaseModel): 
    account_number: str 
    
class GetAccountByAccountIdequest(BaseModel): 
    account_id: uuid.UUID 
    
class GetAccountResponse(BaseModel):
    account_id: str 
    account_number: str 
    currency: str 
    state: AccountStatus
    
    model_config = {
        "from_attribute": True, 
        "extra": "ignore",
    }