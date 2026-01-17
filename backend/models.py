from typing import Optional
from sqlmodel import Field, SQLModel
from datetime import date, datetime

class DailyLog(SQLModel, table=True):
    # La fecha es la Primary Key porque solo deberías tener un registro por día
    date: date = Field(default_factory=datetime.now().date, primary_key=True) 
    
    # Validaciones automáticas: deben ser enteros y no pueden ser negativos (ge=0)
    calories: int = Field(ge=0)
    protein: int = Field(ge=0)
    carbs: int = Field(ge=0)
    fat: int = Field(ge=0)
    
    notes: Optional[str] = None
    
    # Flags para tus "rewards"
    goals_met: bool = Field(default=False)