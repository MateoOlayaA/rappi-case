# Importaciones
import os

def get_environments() -> dict:
    """
    Función que regresa las variables de entorno que tiene el sistema.
    """
    return {
        "code_model_llm"    : os.getenv("CODE_MODEL_LLM"),
        "telegram_bot_token": os.getenv("TELEGRAM_BOT_TOKEN"),
        "telegram_chat_id"  : os.getenv("TELEGRAM_CHAT_ID"),
    }