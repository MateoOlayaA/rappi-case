def generate_alert(zone: str, risk_result: dict, forecast: int, current_earnings_live: float = None, secondary_zones: list = None):
    """
    Construye un mensaje según la condición meteorológica y el riesgo operacional de la zona.
    """
    secondary_zones = secondary_zones or []

    has_precipitation = risk_result["has_precipitation"]
    weather_condition = risk_result["weather_condition"]
    
    is_critical_hour  = risk_result["is_critical_hour"]
    critical_hour     = risk_result["critical_hour"]
    
    historical_ratio     = risk_result["zone_saturation"]
    current_earnings     = risk_result["current_earnings"]
    recommended_earnings = risk_result["recommended_earnings"]
    
    # Si no existe ninguna condición de alerta
    if not has_precipitation and not is_critical_hour:
        return f"Zona: {zone}\nEstado: SIN ALERTA"
    
    # Traducción del periodo crítico
    period_mapping = {
        "midday": "MEDIODÍA",
        "night": "NOCHE"
    }
    
    # Información adicional
    message = [
        f"ZONA DE MONITOREO OPERACIONAL - {zone}"
    ]
    
    # Evaluación de lluvia
    if has_precipitation:
        priority_mapping = {
            "PREVENTIVE": "PREVENTIVO",
            "HIGH_ATTENTION": "MODERADO",
            "HIGH": "ALTO"
        }
        
        priority      = risk_result["rain_priority"]
        risk_level    = priority_mapping.get(priority, "POR EVALUAR")
        precipitation = risk_result["precipitation_zone"]
    
        message.extend([
            "",
            "RIESGO METEOROLÓGICO",
            f"Precipitación esperada: {precipitation:.1f} mm/hr "
            f"durante las próximas {forecast} horas",
            f"Nivel de riesgo: {risk_level}"
        ])
        
    # Evaluación de hora crítica
    if is_critical_hour:
        period_name = period_mapping.get(
            critical_hour, critical_hour
        )
        
        message.extend([
            "",
            f"ALERTA OPERACIONAL - HORA PICO: {period_name}",
            "Se aproxima un periodo de mayor actividad operacional."
        ])
    
    # Ratio de saturación histórico y recomendación earnings
    historical_ratio     = risk_result["zone_saturation"]
    recommended_earnings = risk_result["recommended_earnings"]
    
    if historical_ratio is not None:
        message.extend([
            "",
            f"Ratio histórico de saturación: {historical_ratio:.2f}"
        ])
    
    if (
        current_earnings is not None
        and recommended_earnings is not None
        and recommended_earnings > current_earnings
    ):
        action = (
            f"Evaluar incremento de earnings de "
            f"{current_earnings:.2f} a "
            f"{recommended_earnings:.2f} MXN."
        )
    else:
        action = "Monitorear la operación y evaluar incentivos."
        
    message.append(f"Acción recomendada: {action}")
    
    # Zonas secundarias
    if secondary_zones:
        message.append(f"Zonas secundarias a monitorear: {', '.join(secondary_zones)}")
    
    return "\n".join(message)