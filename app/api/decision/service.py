# Importaciones
from .schemas import Decision

from modulo2_motor_alertas.services.decision_engine_service import DecisionEngineService

class DecisionService:
    
    def __init__(self, decision_engine: DecisionEngineService):
        self.decision_engine = decision_engine
    
    def create(self, input_decision: Decision):
        """
        Método que generar el output de alerta
        """
        return self.decision_engine.process(
            current_time=input_decision.current_time,
            zone=input_decision.zone,
            source=input_decision.source,
        )