from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.crud.habit import habit as crud_habit
from backend.schemas.habit import Habit, HabitCreate, HabitUpdate
from backend.config import settings
from backend.database.session import get_db

router = APIRouter()


# ==================== CREATE ====================
@router.post("/", response_model=Habit)
def create_habit(habit: HabitCreate, db: Session = Depends(get_db), user_id: int = 1):
    return crud_habit.create(db=db, obj_in=habit, user_id=user_id)


# ==================== READ ALL (ВАЖНО: ДО /{habit_id}!) ====================
@router.get("/all-active", response_model=list[Habit])
def get_all_active_habits(db: Session = Depends(get_db)):
    """Получение всех активных привычек всех пользователей (для scheduler)"""
    return crud_habit.get_all_active_habits(db=db)


# ==================== READ LIST ====================
@router.get("/", response_model=list[Habit])
def read_habits(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), user_id: int = 1):
    return crud_habit.get_multi_by_user(db=db, user_id=user_id, skip=skip, limit=limit)


# ==================== READ TODAY ====================
@router.get("/today", response_model=list[Habit])
def get_todays_habits(db: Session = Depends(get_db), user_id: int = 1):
    return crud_habit.get_todays_habits(db=db, user_id=user_id)


# ==================== TRANSFER ====================
@router.post("/transfer", response_model=list[Habit])
def transfer_habits(db: Session = Depends(get_db), user_id: int = 1):
    return crud_habit.transfer_habits(db=db, user_id=user_id, habit_period_days=settings.HABIT_PERIOD_DAYS)


# ==================== READ SINGLE (ВАЖНО: ПОСЛЕ /all-active!) ====================
@router.get("/{habit_id}", response_model=Habit)
def read_habit(habit_id: int, db: Session = Depends(get_db), user_id: int = 1):
    habit = crud_habit.get_by_user_and_id(db=db, user_id=user_id, habit_id=habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return habit


# ==================== UPDATE ====================
@router.put("/{habit_id}", response_model=Habit)
def update_habit(habit_id: int, habit: HabitUpdate, db: Session = Depends(get_db), user_id: int = 1):
    db_habit = crud_habit.get_by_user_and_id(db=db, user_id=user_id, habit_id=habit_id)
    if not db_habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return crud_habit.update(db=db, db_obj=db_habit, obj_in=habit)


# ==================== DELETE ====================
@router.delete("/{habit_id}", response_model=Habit)
def delete_habit(habit_id: int, db: Session = Depends(get_db), user_id: int = 1):
    db_habit = crud_habit.get_by_user_and_id(db=db, user_id=user_id, habit_id=habit_id)
    if not db_habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return crud_habit.remove(db=db, id=habit_id)


# ==================== TRACK ====================
@router.post("/{habit_id}/track", response_model=Habit)
def track_habit(habit_id: int, is_completed: bool, db: Session = Depends(get_db), user_id: int = 1):
    db_habit = crud_habit.get_by_user_and_id(db=db, user_id=user_id, habit_id=habit_id)
    if not db_habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return crud_habit.update_tracking(db=db, habit=db_habit, is_completed=is_completed)