from sqlalchemy.orm import Session
from backend.crud.base import CRUDBase
from backend.models.user import User
from backend.schemas.user import UserCreate, UserUpdate
from backend.security import get_password_hash, verify_password

class CRUDUser(CRUDBase[User, UserCreate, UserUpdate]):
    def get_by_telegram_id(self, db: Session, *, telegram_id: str) -> User:
        return db.query(User).filter(User.telegram_id == telegram_id).first()

    def create(self, db: Session, *, obj_in: UserCreate) -> User:
        db_obj = User(
            telegram_id=obj_in.telegram_id,
            username=obj_in.username,
            full_name=obj_in.full_name,
            hashed_password=get_password_hash(obj_in.password),
            is_active=True
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def authenticate(self, db: Session, *, telegram_id: str, password: str) -> User:
        user = self.get_by_telegram_id(db, telegram_id=telegram_id)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user

user = CRUDUser(User)