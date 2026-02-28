import logging
from abc import ABC
from typing import Tuple, AsyncGenerator
from contextlib import asynccontextmanager

from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_connection

class BaseRepo(ABC):
    def __init__(self, conn: AsyncSession | None = None) -> None:
        self.conn = conn
        self.logger = logging.getLogger(self.__class__.__name__)
    
    @asynccontextmanager
    async def session_scope(self, new_conn: AsyncSession | None = None) -> AsyncGenerator[AsyncSession, None]:
        if new_conn:
            yield new_conn
            return 
        
        if self.conn:
            yield self.conn
            return
        
        async with get_connection() as conn:
            yield conn
    
    @asynccontextmanager
    async def transaction_scope(self, new_conn: AsyncSession | None = None):
        should_commit = True if not new_conn and not self.conn else False 
        async with self.session_scope(new_conn) as session: 
            try:
                yield session
                if should_commit:
                    await session.commit()
            except Exception as e:
                self.logger.critical(f"Exception Faced at {self.__class__.__name__} in {self.transaction_scope.__name__} as {e}")
                await session.rollback()
                raise