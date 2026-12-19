# Importaciones
import openmeteo_requests
import requests_cache
import pandas as pd

from retry_requests import retry

# Configurar caché
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)

# Configurar reintentos
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)

# Inicializar cliente
openmeteo = openmeteo_requests.Client(session = retry_session)

def get_weather_forecast(latitude, longitude) -> pd.DataFrame:
    """
    Consulta el pronóstico horario de precipitación para una ubicación específica de Monterrey, México.
    
    El proceso consulta varios pronósticos que pueden ocurrir varias horas del día actual.
    
    Por ejemplo: 
    
    - forecast_days = 1 -> regresa valores desde las 00:00 hasta las 23:00 de ese mismo día.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {
        "latitude"     : latitude,
        "longitude"    : longitude,
        "daily"        : "precipitation_hours", # Número total de horas con precipitación durante el día
        "hourly"       : ["precipitation_probability", "precipitation", "rain"], # Pronostico horario
        "current"      : "precipitation",
        "timezone"     : "auto",
        "forecast_days": 1, # Solicitando pronóstico del día correspondiente
    }
    
    responses = openmeteo.weather_api(url=url, params=params)
    response  = responses[0]
    
    # Obtener información horaria
    hourly = response.Hourly()
    
    precipitation_probability = hourly.Variables(0).ValuesAsNumpy() # Probabilidad de precipitación en esa hora del día
    precipitation             = hourly.Variables(1).ValuesAsNumpy() # Cantidad total de precipitación pronosticada en esa hora (mm)
    rain                      = hourly.Variables(2).ValuesAsNumpy() # Cantidad de lluvia (mm)
    
    # Construir fechas con la zona horaria de Monterrey
    timezone = response.Timezone().decode("utf-8")
    
    dates =pd.date_range(
        start=pd.to_datetime(hourly.Time(), unit="s", utc=True),
        end=pd.to_datetime(hourly.TimeEnd(), unit="s", utc=True),
        freq=pd.Timedelta(seconds=hourly.Interval()),
        inclusive="left"
    ).tz_convert(timezone)
    
    # Construir DataFrame
    df_forecast = pd.DataFrame({
        "TIME": dates,
        "PRECIPITATION_PROBABILITY": precipitation_probability,
        "PRECIPITATION_MM": precipitation,
        "RAIN_MM": rain
    })
    
    return df_forecast