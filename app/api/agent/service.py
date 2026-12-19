# Importaciones
from .schemas import ChatAgent
from modulo3_agente_telegram.services.notification_agent_service import NotificationAgentService

class NotificationService:
    
    def __init__(self, notification_agent_service: NotificationAgentService):
        self.notification_agent_service = notification_agent_service
    
    def process_request(self, chat: ChatAgent):
        """
        Servicio encargado de envíar la petición al agente
        para generar una respuesta correspondiente.
        """
        return self.notification_agent_service.process(
            current_time=chat.current_time,
            source=chat.source,
            message=chat.input_user,
            thread_id=chat.thread_id,
        )
    