# Cargando variables de entorno
from dotenv import load_dotenv
load_dotenv()

# Importaciones
from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.api.decision.router import router as decision_router
from app.api.agent.router import router as agent_router

from modulo2_motor_alertas.services.decision_engine_service import DecisionEngineService
from modulo3_agente_telegram.agent.notification_agent import create_notification_agent
from modulo3_agente_telegram.services.notification_agent_service import NotificationAgentService

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Función que se ejecuta una sola vez cuando se inicializa la aplicación FastAPI.
    """
    # Instanciar servicio del motor de decisión
    decision_engine_service = DecisionEngineService()
    
    # Crear workflow del agente
    notification_agent = create_notification_agent()
    
    # Instancia servicio del proceso del agente
    notification_agent_service = NotificationAgentService(agent_workflow=notification_agent)

    # Guardando servicio en el estado de la API
    app.state.decision_engine_service    = decision_engine_service
    app.state.notification_agent_service = notification_agent_service
    
    yield
    
# Inicializando FastAPI
app = FastAPI(title="Rappi Case", lifespan=lifespan)

# Agregando router de cada dominio
app.include_router(router=decision_router)
app.include_router(router=agent_router)