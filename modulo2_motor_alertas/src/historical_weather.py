# Importaciones
from pathlib import Path
import pandas as pd

BASE_DIR     = Path(__file__).resolve().parents[2]
DATASET_PATH = BASE_DIR / "data" / "rappi_delivery_case_data.xlsx"

# Leer dataset
df = pd.read_excel(DATASET_PATH, sheet_name=0)

def get_historical_weather(zone: str, target_date: str):
    """
    Consulta el dataset histórico
    """
    # Filtrar zona y fecha
    data = df[ (df["ZONE"] == zone) & (df["DATE"] == target_date) ].copy()

    if data.empty:
        raise ValueError(
            f"No existen registros para {zone} "
            f"en la fecha {target_date}"
        )

    # Construir columna TIME
    data["TIME"] = (
        pd.to_datetime(data["DATE"]) +
        pd.to_timedelta(data["HOUR"], unit="h")
    )

    # Asignar zona horaria de Monterrey
    data["TIME"] = data["TIME"].dt.tz_localize("America/Monterrey")

    # Adaptar al formato de Open-Meteo
    weather = data[["TIME", "PRECIPITATION_MM"]].copy()

    weather["PRECIPITATION_PROBABILITY"] = float("nan")
    weather["RAIN_MM"] = weather["PRECIPITATION_MM"]

    weather = weather[
        [
            "TIME",
            "PRECIPITATION_PROBABILITY",
            "PRECIPITATION_MM",
            "RAIN_MM"
        ]
    ]

    return weather.sort_values("TIME").reset_index(drop=True)