# Importaciones
import pandas as pd

def evaluate_secondary_zones(
    main_zone: str, 
    coordinates_zones: dict, 
    time_now: pd.Timestamp, 
    source: str,
    forecast: int,
    get_weather_forecast,
    get_historical_weather,
    assess_operational_risk
):
    """
    Función que revisar las demás zonas
    """
    secondary_zones = []

    for zone, coordinates in coordinates_zones.items():

        # Excluir la zona que ya fue evaluada
        if zone == main_zone:
            continue

        # Obtener información meteorológica
        if source == "realtime":
            forecasts_zone = get_weather_forecast(
                latitude=coordinates["latitude"],
                longitude=coordinates["longitude"],
            )

        elif source == "historical":
            forecasts_zone = get_historical_weather(
                zone=zone,
                target_date=time_now.strftime("%Y-%m-%d"),
            )

        # Evaluar riesgo operacional
        risk_data = assess_operational_risk(
            forecast_h=forecast,
            time_now=time_now,
            weather_forecast_zone=forecasts_zone,
            zone=zone
        )

        # Guardar únicamente las zonas que requieren revisión
        if risk_data["has_alert_condition"]:
            secondary_zones.append({
                "zone": zone,
                "weather_condition": risk_data["weather_condition"],
                "critical_hour": risk_data["critical_hour"],
                "rain_priority": risk_data["rain_priority"],
                "precipitation_zone": risk_data["precipitation_zone"],
            })

    return {
        "information": secondary_zones,
        "zones": [ zone for zone in coordinates_zones.keys() if zone != main_zone ],
    }