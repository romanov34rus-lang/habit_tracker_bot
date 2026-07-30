from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List


class HabitBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    reminder_time: Optional[str] = "09:00"
    period_days: Optional[int] = 21


class HabitCreate(HabitBase):
    pass


class HabitUpdate(HabitBase):
    is_active: Optional[bool] = None
    name: Optional[str] = None
    description: Optional[str] = None
    reminder_time: Optional[str] = None
    period_days: Optional[int] = None


class HabitInDB(HabitBase):
    id: int
    user_id: int
    is_active: bool = True
    created_at: int
    last_tracked: Optional[int] = None
    streak: int = 0
    total_completed: int = 0
    completion_rate: float = 0.0

    model_config = ConfigDict(from_attributes=True)


class Habit(HabitInDB):
    pass


class HabitTracking(BaseModel):
    id: Optional[int] = None
    date: int
    is_completed: bool

    model_config = ConfigDict(from_attributes=True)


class HabitWithTracking(Habit):
    tracking: List[HabitTracking] = []