# Importaciones
from pathlib import Path
import json
import pandas as pd

BASE_DIR    = Path(__file__).resolve().parents[1]
CONFIG_PATH = BASE_DIR / "config" / "alert_rules.json"

def assess_operational_risk(weather_forecast_zone: pd.DataFrame, zone: str, forecast_h: int, time_now):
    """
    Función encargada de evaluar el riesgo operacional según las reglas históricas.
    
    Args:
        - weather_forecast_zone: dataframe con los datos de pronóstico para una zona.
        - zone: zona que se está revisando
        - time_now: hora actual de la revisión
    """
    # Abriendo archivo json con las reglas
    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        rules = json.load(file)
        
        # Definiendo un forecast con una ventana de acción de 2 horas
        #time_now = pd.Timestamp.now(tz="America/Monterrey")
        
        # Obteniendo pronóstico a partir del forecast
        forecast_2h = time_now + pd.Timedelta(hours=forecast_h)
        
        forecast_2h_data = weather_forecast_zone[
            weather_forecast_zone["TIME"].dt.floor("h") == forecast_2h.floor("h")
        ]
        
        if forecast_2h_data.empty:
            raise ValueError(f"No se encontró pronóstico para las próximas {forecast_h} horas.")

        # Obtener información del pronóstico
        forecast = forecast_2h_data.iloc[0]

        precipitation_zone        = float(forecast["PRECIPITATION_MM"])
        precipitation_probability = float(forecast["PRECIPITATION_PROBABILITY"])
        
        forecast_time = pd.Timestamp( forecast["TIME"] )
        forecast_hour = forecast_time.hour
        
        # Revisando si el pronóstico está en hora critica
        critical_hours = rules["critical_hours"]
        
        is_critical_hour = any(
            start <= forecast_hour <= end
            for start, end in critical_hours
        )
        
        time_critical_hours = rules["time_periods"]
        
        time_critical_hour = next(
            (
                period
                for period, (start, end) in time_critical_hours.items()
                if start <= forecast_hour <= end
            ),
            None
        )
        
        # Revisando si el pronóstico tiene precipitación
        min_rain_threshold = rules["rain_rules"]["minimun_threshold_mm_h"]
        has_precipitation  = (precipitation_zone >= min_rain_threshold)
        
        rain_priority       = None
        is_high_sensitivity = False
        rain_level          = None
        
        if has_precipitation:
            rain_rules = rules["rain_rules"]
            
            # Clasificando la intensidad de precipitación
            rain_level = next(
                (
                    level
                    for level in rain_rules["levels"]
                    if level["min"] <= precipitation_zone < level["max"]
                ),
                None,
            )
            
            if rain_level:
                rain_priority = rain_level["priority"]
            else:
                rain_priority = None
                
            # Validando si la zona es sensible a la lluvia
            high_sensitivity_zones = rain_rules["high_sensitivity_zones"]
            sensitivity_override   = rain_rules["sensitivity_override"]
            is_high_sensitivity    = zone in high_sensitivity_zones

            if ( is_high_sensitivity and precipitation_zone >= sensitivity_override["minimum_rain_mm_h"] ):
                rain_priority = sensitivity_override["priority"] # Pasa a alerta alta
                
        # Consultando los earnings históricos
        earnings_rules    = rules["earnings_targets_saturation"]
        weather_condition = "rain" if has_precipitation else "no_rain"
        zone_earnings     = earnings_rules.get(zone, {}).get(weather_condition)

        if zone_earnings:
            current_earnings     = zone_earnings["current"]
            earnings_increment   = zone_earnings["increment"]
            recommended_earnings = zone_earnings["recommended"]
        else:
            current_earnings     = None
            earnings_increment   = None
            recommended_earnings = None
            
        # Consultando el ratio histórico de saturación
        saturation_rules = rules["saturation_targets"]
        zone_saturation  = saturation_rules.get(zone, {}).get(weather_condition)
        
        return {
            "forecast_time"       : forecast_time,
            "has_alert_condition" : (is_critical_hour or has_precipitation),
            "precipitation_zone"  : precipitation_zone, # Valor numérico de la precipitación
            "is_critical_hour"    : is_critical_hour,
            "critical_hour"       : time_critical_hour, # Indica los horarios críticos (mediodia y noche)
            "has_precipitation"   : has_precipitation,
            "weather_condition"   : weather_condition,
            "rain_priority"       : rain_priority, # Nivel de riesgo
            "current_earnings"    : current_earnings,
            "earnings_increment"  : earnings_increment,
            "recommended_earnings": recommended_earnings,
            "zone_saturation"     : zone_saturation, # Ratio histórico
        }