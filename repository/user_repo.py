from dataclasses import asdict

from sqlalchemy import text, Session

from model.user import User 
from repository.base_repo import BaseRepo


class UserRepo(BaseRepo):
    def __post_init__(self):
        self.table = 'user'
        
    def add_user(self, user : User, conn: Session | None = None) -> User:
        data = asdict(user)
        data.pop("user_id", None)
        
        columns = ', '.join(list(data.keys()))
        placeholder = ', '.join(f':{k}' for k in data.keys())

        query = text(f"""
            INSERT INTO {self.table} ({columns})
            VALUES ({placeholder})
            RETURNING user_id         
        """)

        with self.transaction_scope(conn) as db: 
            result = db.execute(query, data)        
            if result:
                user_id = result.scalar_one()
                user.user_id = user_id

        return user     
            
    def delete_user(self, user_id: int, conn: Session | None = None) -> None:
        query = text(f"""
            DELETE FROM {self.table}
            WHERE user_id = :user_id
        """)
        
        with self.transaction_scope(conn) as db:
            result = db.execute(query, {
                "user_id" : user_id
            })
            
            
            