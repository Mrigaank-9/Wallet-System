import uuid

from repository.user_repo import UserRepo
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError


from schema.user_schema import (
    AddUserRequest, AddUserResponse,
    removeUserRequest, removeUserResponse
)
from utils.password_manager import PasswordManager
from exceptions.UserExceptions import UsernameAlreadyExists, EmailAlreadyExists
from model.user import User
from service.base_service import BaseService

class UserService(BaseService): 
    def __init__(self, user_repo: UserRepo, password_manager: PasswordManager):
        self.user_repo = user_repo
        self.password_manager = password_manager
        
    async def addUser(self, user_details : AddUserRequest, conn: AsyncSession) -> AddUserResponse:        
        try:
            async with self.transaction_scope(conn):
                user = User(
                    user_id=uuid.uuid4(),
                    **user_details.model_dump(exclude_unset=True)
                )

                await self.user_repo.add_user(user, conn)

        except IntegrityError as e:
            constraint = getattr(e.orig.diag, "constraint_name", None)

            if constraint == "users_username_key":
                raise UsernameAlreadyExists()
            elif constraint == "users_email_key":
                raise EmailAlreadyExists()
            else:
                raise
        return AddUserResponse.model_validate(user)
