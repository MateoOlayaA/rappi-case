# Importaciones
from fastapi import APIRouter, Depends

from app.core.dependencies import get_agent_service
from .schemas import ChatAgent
from .service import NotificationService

# Configuración del router API para el dominio del agente
router = APIRouter(prefix="/notification-agent", tags=["notification-agent"])

# Definiendo endpoints
@router.post(path="/chat")
def chat(chat_DTO: ChatAgent, service: NotificationService = Depends(get_agent_service)):
    """
    Endpoint encargado de enviar la petición al agente.
    """
    return service.process_request(chat=chat_DTO)
