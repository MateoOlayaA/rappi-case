# Importaciones
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Literal

class Decision(BaseModel):
    zone: str = Field(
        ..., 
        description="Zona de la ciudad a revisar",
    )
    
    current_time: datetime | None = Field(
        default=None,
        description="Hora de consulta (opcional)",
    )
    
    source: Literal["realtime", "historical"] = Field(
        default="realtime",
        description="Origen de los datos meteorológicos: tiempo real o histórico",
    )