# Importaciones
from pathlib import Path

import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver

# Directorio base del módulo
BASE_DIR   = Path(__file__).resolve().parent.parent
MEMORY_DIR = BASE_DIR / "memory"
MEMORY_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH    = MEMORY_DIR / "notification_agent.db"

# Estableciendo conexión
connection = sqlite3.connect(
    str(DB_PATH),
    check_same_thread=False,
)

checkpointer_memory = SqliteSaver(conn=connection)