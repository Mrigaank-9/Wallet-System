import logging
from abc import ABC, abstractmethod
from typing import Tuple
from contextlib import contextmanager

from sqlalchemy.orm import Session

from core.database import get_connection

class BaseRepo(ABC):
    def __init__(self, conn: Session | None = None) -> None:
        self.conn = conn
        self.logger = logging.getLogger(self.__class__.__name__)
     
    @contextmanager
    def session_scope(self, new_conn: Session | None = None) -> Session:
        if new_conn:
            yield new_conn
            return 
        
        if self.conn:
            yield self.conn
            return
        
        conn =  get_connection()
        try:
            yield conn
        finally:
            conn.close()
    
    @contextmanager
    def transaction_scope(self, new_conn: Session | None = None):
        should_commit = True if not new_conn and not self.conn else False 
        with self.session_scope(new_conn) as session: 
            try:
                yield session
                if should_commit:
                    session.commit()
            except Exception as e:
                self.logger.critical(f"Exception Faced at {self.__class__.__name__} in {self.transaction_scope.__name__} as {e}")
                session.rollback()
                raise