# Importaciones
from fastapi import APIRouter, Depends

from app.core.dependencies import get_decision_service
from .schemas import Decision
from .service import DecisionService

# Configurando Router para el dominio de Decision Engine
router = APIRouter(prefix="/decision", tags=["decision"])

# Endpoints
@router.post(path="/create")
def create_decision(input_decision: Decision, service: DecisionService = Depends(get_decision_service)):
    """
    Endpoint que crea una decisión según el motor definido
    """
    return service.create(input_decision=input_decision)