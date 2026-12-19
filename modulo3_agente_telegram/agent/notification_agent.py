# Importaciones
from langchain.agents import create_agent
from langgraph.checkpoint.sqlite import SqliteSaver

from config.envs import get_environments

from modulo3_agente_telegram.models.google_gemini import GoogleModelProvider
from modulo3_agente_telegram.tools.notification_agent_tools import NotificationAgentToolkit
from modulo3_agente_telegram.prompts.notification_agent_prompt import SYSTEM_PROMPT
from modulo3_agente_telegram.memory.notification_agent_memory import checkpointer_memory
from modulo3_agente_telegram.state.notification_agent_state import NotificationAgentState

# Obteniendo variables de entorno
envs = get_environments()

class NotificationAgent:
    
    def __init__(self, model_llm, memory, prompt: str, tools: list, name_agent: str):
        self.model_main = model_llm
        self.tools      = tools
        self.name_agent = name_agent
        self.memory     = memory
        self.prompt     = prompt
    
    def build(self):
        """
        Método encargado de construir el agente con todos sus componentes.
        """ 
        agent = create_agent(
            name=self.name_agent,
            model=self.model_main,
            tools=self.tools,
            system_prompt=self.prompt,
            checkpointer=self.memory,
            state_schema=NotificationAgentState, # Definiendo estado del grafo para el agente
            debug=False, # Observando los logs del proceso ejecutado internamente por el agente
        )
        
        return agent
    
# Instanciando componentes para el agente
toolkit     = NotificationAgentToolkit()
google      = GoogleModelProvider()
model_main  = google.get_model(code_model=envs["code_model_llm"], temperature=0)

def create_notification_agent():
    """
    Instancia global del workflow del agente, compilada una sola vez
    al importar el módulo. Esto permite usarse directamente en el servicio.
    """
    return NotificationAgent(
        model_llm=model_main,
        memory=checkpointer_memory,
        prompt=SYSTEM_PROMPT,
        tools=toolkit.get_tools(),
        name_agent="notification_agent",
    ).build()