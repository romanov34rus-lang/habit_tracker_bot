from sqlalchemy import Column, Integer, String, Boolean, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from backend.database.base import Base

class Habit(Base):
    __tablename__ = "habits"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(Integer, default=lambda: int(datetime.now().timestamp()))
    last_tracked = Column(Integer, nullable=True)
    streak = Column(Integer, default=0)
    total_completed = Column(Integer, default=0)
    completion_rate = Column(Float, default=0.0)
    reminder_time = Column(String, default="09:00")
    period_days = Column(Integer, default=21)
    user = relationship("User", back_populates="habits")
    tracking = relationship("HabitTracking", back_populates="habit", cascade="all, delete-orphan")

class HabitTracking(Base):
    __tablename__ = "habit_tracking"
    id = Column(Integer, primary_key=True, index=True)
    habit_id = Column(Integer, ForeignKey("habits.id"), nullable=False)
    date = Column(Integer, default=lambda: int(datetime.now().timestamp()))
    is_completed = Column(Boolean, default=False)
    habit = relationship("Habit", back_populates="tracking")