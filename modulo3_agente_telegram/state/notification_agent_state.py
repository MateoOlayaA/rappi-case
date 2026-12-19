# IMPORTACIONES
from langchain.agents import AgentState

class NotificationAgentState(AgentState):
    """
    Estado del agente que maneja internamente en su proceso cuando se invoca cada vez.
    
    Al usar la clase AgentState, se hereda el atributo "messages".
    """
    source: str
    current_time: str