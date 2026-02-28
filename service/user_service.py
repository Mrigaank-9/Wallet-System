import uuid

from repository.user_repo import UserRepo
from sqlalchemy.ext.asyncio import AsyncSession

from schema.user_schema import (
    AddUserRequest, AddUserResponse
)
from utils.password_manager import PasswordManager

class UserService: 
    def __init__(self, user_repo: UserRepo, conn: AsyncSession, password_manager: PasswordManager):
        self.user_repo = user_repo
        self.conn = conn 
        self.password_manager = password_manager
        
    async def addUser(self, user_details : AddUserRequest):
        user_id = uuid.uuid4()
        username = user_details.username
        email = user_details.email
        
        if await self.user_repo.find_user_using_username(username):
            raise  