# Importaciones
from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Dict, Literal, Optional, Any

# Definiendo modelo pydantic de entrada
class ChatAgent(BaseModel):
    input_user: str = Field(
        ...,
        min_length=3,
        description="Consulta del usuario",
    )
    
    thread_id: str = Field(
        ...,
        description="Identificador del hilo de la conversación o chat",
    )
    
    source: Literal["realtime", "historical"] = Field(
        default="realtime",
        description="Origen de los datos meteorológicos: tiempo real o histórico",
    )
    
    current_time: datetime | None = Field(
        default=None,
        description="Hora de consulta (opcional)",
    )