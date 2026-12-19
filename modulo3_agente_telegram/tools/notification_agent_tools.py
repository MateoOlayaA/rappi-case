# Importaciones
import requests
from langchain.tools import tool, ToolRuntime

from config.envs import get_environments
from modulo2_motor_alertas.services.decision_engine_service import DecisionEngineService

# Cargando variables de entorno
envs = get_environments()

class NotificationAgentToolkit:
    
    def __init__(self):
        pass
    
    def get_tools(self):
        """
        Método que regresa todas las tools que va a utilizar el agente de notificaciones.
        """
        return [
            self.check_engine_warning,
            self.send_notification_telegram,
        ]
        
    @tool(
        name_or_callable="check_engine_warning",
        description="""Herramienta encargada de evaluar el nivel de riesgo""",
    )
    def check_engine_warning(zone: str, runtime: ToolRuntime) -> dict:
        """
        Herramienta encargada de consultar el nivel de riesgo que presenta una zona en concreto.
        
        Args:
            - zone: nombre de la zona para consultar nivel de riesgo.
        """
        try:
            # Obteniendo el estado del agente
            state_agent = runtime.state
            
            # Instanciando proceso para consultar riesgos
            decision_engine_service = DecisionEngineService()
            
            # Resultado de la consulta
            risk_result = decision_engine_service.process(
                source=state_agent["source"],
                current_time=state_agent["current_time"],
                zone=zone,
            )
            
            return {
                "success" : True,
                "response": risk_result
            }
        
        except Exception as e:
            return {
                "success" : False,
                "response": None,
                "error"   : "No se pudo consultar los datos de riesgo para la zona",
            }
            
    @tool(
        name_or_callable="send_notification_telegram",
        description="Herramienta encargada de enviar una notificación de alerta"
    )
    def send_notification_telegram(message: str):
        """
        Herramienta encargada de enviar una notificación a telegram.
        
        Args:
            - message: contenido de la notificación.
        """
        try:
            token   = envs["telegram_bot_token"]
            chat_id = envs["telegram_chat_id"]
            
            url = f"https://api.telegram.org/bot{token}/sendMessage"
            
            response = requests.post(
                url,
                json={
                    "chat_id": chat_id,
                    "text": message
                },
                timeout=15
            )
            
            response.raise_for_status()
            result = response.json()

            if not result.get("ok"):
                return {
                    "success" : False,
                    "response": None,
                    "error"   : "Telegram no pudo enviar el mensaje"
                }

            return {
                "success" : True,
                "response": "Notificación enviada correctamente"
            }
            
        except Exception as e:
            return {
                "success" : False,
                "response": None,
                "error"   : "Problemas al ejecutar la herramienta de telegram"
            }