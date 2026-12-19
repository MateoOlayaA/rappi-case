from fastapi import Request
from app.api.decision.service import DecisionService
from app.api.agent.service import NotificationService

def get_decision_service(request: Request) -> DecisionService:
    """
    Regresa el servicio del motor de decisión definido para el dominio de decision
    """
    decision_engine_service = request.app.state.decision_engine_service
    
    return DecisionService(
        decision_engine=decision_engine_service,
    )
    
def get_agent_service(request: Request) -> NotificationService:
    """
    Función que regresa una instancia del servicio del agente que tiene el dominio notification.
    """
    notification_agent_service = request.app.state.notification_agent_service
    
    return NotificationService(
        notification_agent_service=notification_agent_service,
    )