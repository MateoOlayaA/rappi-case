# Importaciones
import traceback

class NotificationAgentService:
    
    def __init__(self, agent_workflow):
        self.agent = agent_workflow
        
    def process(self, message: str, thread_id: str, source: str, current_time: str) -> dict:
        """
        Método encargado de invocar al agente.
        """
        try:
            # Configuraciones adicionales para el agente
            config = {"configurable": {"thread_id": thread_id}}
            
            # Estado del grafo para el agente de notificaciones
            state_agent = {
                "source": source,
                "current_time": current_time,
                "messages":[
                    {
                        "role": "user",
                        "content": message,
                    },
                ],
            }
            
            response = self.agent.invoke(
                state_agent,
                config=config,
            )
            
            return {
                "success": True,
                "message": response['messages'][-1].content,
            }
            
        except Exception as e:
            traceback.print_exc()
            
            return {
                "success" : False,
                "response": None,
            }
    
    def _extract_agent_result_with_invoke(self, agent_response) -> str:
        """
            Método encargado de organizar la respuesta generada por el agente durante su proceso.
            
            Dado que el agente está construido sobre LangGraph, el workflow
            conserva un estado del grafo, y dicho estado, tiene una atributo "messages"
            que tiene una lista de mensajes enviados por el usuario y los mensajes
            generados por el agente.
            
            La estructura del estado es la siguiente:
            
            {
                "messages": [
                    HumanMessage(...),
                    IAMessage(...),
                    IAMessage(tool_call),
                    ToolMessage(...),
                    IAMessage(...),
                ],
            }
        """
        # Tomando lista de mensajes
        messages = agent_response.get("messages", [])
    
        # Obteniendo el último mensaje de la lista
        last_message = messages[-1]
        
        # Organizando último mensaje generado por el agente de IA
        if isinstance(last_message.content, str):
            return last_message.content
        
        return last_message.content[0]["text"]