# Importaciones
import json
from pathlib import Path

BASE_DIR     = Path(__file__).resolve().parents[1]
HISTORY_PATH = BASE_DIR / "config" / "alert_history.json"

def load_history():
    """
    Carga el historial de alertas.
    """
    HISTORY_PATH.parent.mkdir(parents=True, exist_ok=True)

    if not HISTORY_PATH.exists():
        save_history({"zones": {}})

    with open(HISTORY_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

def save_history(data):
    """
    Guarda el historial de alertas.
    """
    with open(HISTORY_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def should_notify(zone, weather_condition, day_period, priority):
    """
    Determina si debe enviarse una nueva alerta.
    """
    data = load_history()

    current_combination = {
        "weather_condition": weather_condition,
        "day_period"       : day_period,
        "priority"         : priority
    }

    previous_combination = data["zones"].get(zone)

    # Notificar si es la primera alerta o si hubo cambios.
    if previous_combination != current_combination:
        data["zones"][zone] = current_combination
        
        save_history(data)

        return True

    return False

def clear_zone(zone):
    """
    Elimina el historial de una zona cuando ya no tiene alerta.
    """
    data = load_history()

    if zone in data["zones"]:
        del data["zones"][zone]
        save_history(data)
