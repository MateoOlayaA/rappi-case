# Importaciones
import pandas as pd

from modulo2_motor_alertas.src.zone_mapping import polygon_wkt_transformation_to_coordinates
from modulo2_motor_alertas.src.weather_api import get_weather_forecast
from modulo2_motor_alertas.src.risk_engine import assess_operational_risk
from modulo2_motor_alertas.src.alert_manager import generate_alert
from modulo2_motor_alertas.src.historical_weather import get_historical_weather
from modulo2_motor_alertas.src.check_areas import evaluate_secondary_zones
from modulo2_motor_alertas.src.alert_deduplicator import (
    should_notify,
    clear_zone,
)

class DecisionEngineService:
    
    def __init__(self):
        self.forecast = 2
    
    def process(self, zone: str, current_time = None, source: str = "realtime"):
        """
        Método que ejecuta todo el proceso de decisión de riesgo.
        """
        # Obtener las coordenadas de todas las zonas
        coordinates_zones = polygon_wkt_transformation_to_coordinates()
        
        # Convertir la hora recibida desde la API
        if current_time is None:
            time_now = pd.Timestamp.now(tz="America/Monterrey")
        else:
            # Hora enviada desde la API para usar el histórico
            time_now = pd.Timestamp(current_time)

            # Normalizar a la zona horaria de Monterrey
            if time_now.tz is None:
                raise ValueError("current_time debe incluir información de zona horaria")

            time_now = time_now.tz_convert("America/Monterrey")
        
        # Obtener pronósticos para una zona en particular
        if source == "realtime":
            coordinates_zone = coordinates_zones.get(zone, "")
            
            forecasts_zone = get_weather_forecast(
                latitude=coordinates_zone.get("latitude"),
                longitude=coordinates_zone.get("longitude"),
            )
        else:
            # Obteniendo pronóstico desde el historico (simulación)
            forecasts_zone = get_historical_weather(
                zone=zone,
                target_date=time_now.strftime("%Y-%m-%d"),    
            )
        
        # Obteniendo datos de riesgo según el pronóstico        
        risk_data = assess_operational_risk(
            forecast_h=self.forecast,
            time_now=time_now,
            weather_forecast_zone=forecasts_zone,
            zone=zone
        )
        
        # Revisando si es necesario enviar de nuevo la alerta
        if risk_data["has_alert_condition"]:
            notify = should_notify(
                zone=zone,
                weather_condition=risk_data["weather_condition"],
                day_period=risk_data["critical_hour"],
                priority=risk_data["rain_priority"]
            )
        else:
            notify = False
            clear_zone(zone)
            
        # Revisando las demás zonas
        secondary_zones = evaluate_secondary_zones(
            source=source,
            time_now=time_now,
            get_historical_weather=get_historical_weather,
            forecast=self.forecast,
            assess_operational_risk=assess_operational_risk,
            get_weather_forecast=get_weather_forecast,
            coordinates_zones=coordinates_zones,
            main_zone=zone,
        )
        
        # Generando output
        result_alert = generate_alert(
            forecast=self.forecast,
            current_earnings_live=None,
            risk_result=risk_data,
            secondary_zones=secondary_zones["zones"],
            zone=zone,
        )
        
        return {
            "has_alert_condition": risk_data["has_alert_condition"],
            "should_notify": notify, # Si es true, envía la alerta. Si es false, no envía la alerta
            "message": result_alert,
        }
        