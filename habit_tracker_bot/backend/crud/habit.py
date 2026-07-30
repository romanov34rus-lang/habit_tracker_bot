from datetime import datetime
from sqlalchemy.orm import Session
from backend.crud.base import CRUDBase
from backend.models.habit import Habit, HabitTracking
from backend.schemas.habit import HabitCreate, HabitUpdate

class CRUDHabit(CRUDBase[Habit, HabitCreate, HabitUpdate]):
    def get_multi_by_user(self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100) -> list:
        return db.query(Habit).filter(Habit.user_id == user_id).offset(skip).limit(limit).all()

    def get_by_user_and_id(self, db: Session, *, user_id: int, habit_id: int) -> Habit:
        return db.query(Habit).filter(Habit.id == habit_id, Habit.user_id == user_id).first()

    def create(self, db: Session, *, obj_in: HabitCreate, user_id: int) -> Habit:
        db_obj = Habit(user_id=user_id, name=obj_in.name, description=obj_in.description, reminder_time=obj_in.reminder_time, period_days=obj_in.period_days)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update_tracking(self, db: Session, *, habit: Habit, is_completed: bool) -> Habit:
        tracking = HabitTracking(habit_id=habit.id, date=int(datetime.now().timestamp()), is_completed=is_completed)
        db.add(tracking)
        if is_completed:
            habit.total_completed += 1
            habit.streak += 1
        else:
            habit.streak = 0
        habit.last_tracked = int(datetime.now().timestamp())
        db.commit()
        db.refresh(habit)
        return habit

    def get_todays_habits(self, db: Session, *, user_id: int) -> list:
        return db.query(Habit).filter(Habit.user_id == user_id, Habit.is_active == True).all()

    def transfer_habits(self, db: Session, *, user_id: int, habit_period_days: int) -> list:
        habits = db.query(Habit).filter(Habit.user_id == user_id, Habit.is_active == True, Habit.streak < habit_period_days).all()
        for habit in habits:
            habit.last_tracked = int(datetime.now().timestamp())
        db.commit()
        return db.query(Habit).filter(Habit.user_id == user_id, Habit.is_active == True).all()

    def get_all_active_habits(self, db: Session) -> list:
        """Получение всех активных привычек всех пользователей"""
        return (
            db.query(Habit)
            .filter(Habit.is_active == True)
            .all()
        )

habit = CRUDHabit(Habit)