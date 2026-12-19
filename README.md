# Proyecto: Sistema de alertas operacionales

## Índice

1. [Instalación del proyecto y ejecución](#instalación-del-proyecto-y-ejecución)
2. [Módulo 1: Análisis exploratorio de datos operacionales](#módulo-1-análisis-exploratorio-de-datos-operacionales)
   - [Descripción](#descripción)
   - [Tecnologías utilizadas](#tecnologías-utilizadas)
   - [Requisitos previos](#requisitos-previos)
   - [Configuración del kernel de Jupyter](#configuración-del-kernel-de-jupyter)
   - [Ejecución del análisis](#ejecución-del-análisis)
   - [Estructura del módulo](#estructura-del-módulo)
   - [Consideraciones](#consideraciones)
3. [Módulo 2: Motor de decisiones y análisis forecast](#módulo-2-motor-de-decisiones-y-análisis-forecast)
   - [Descripción](#descripción-1)
   - [Funcionamiento](#funcionamiento)
   - [Tecnologías usadas](#tecnologías-usadas)
   - [Requisitos previos](#requisitos-previos-1)
   - [Consumo del servicio mediante API](#consumo-del-servicio-mediante-api)
   - [Ejemplo de consumo](#ejemplo-de-consumo)
4. [Módulo 3: Agente inteligente de notificaciones](#módulo-3-agente-inteligente-de-notificaciones)
   - [Descripción](#descripción-2)
   - [Arquitectura y funcionamiento](#arquitectura-y-funcionamiento)
   - [Herramientas del agente](#herramientas-del-agente)
   - [Tecnologías utilizadas](#tecnologías-utilizadas-1)
   - [Requisitos previos](#requisitos-previos-2)
   - [Variables de entorno](#variables-de-entorno)
   - [Consumo del servicio mediante API](#consumo-del-servicio-mediante-api-1)
   - [Ejemplo de consumo](#ejemplo-de-consumo-1)
   - [Configuración del bot de Telegram](#configuración-del-bot-de-telegram)

## Instalación proyecto y ejecución

### Requisitos previos

- Python instalado.
- [uv](https://docs.astral.sh/uv/) instalado para la gestión de dependencias y entornos virtuales.

### Instalación de dependencias

Desde el directorio raíz del proyecto, ejecutar el siguiente comando para instalar las dependencias definidas en `pyproject.toml` y sincronizar el entorno virtual:

```bash
uv sync
```

### Ejecución de la API

Los módulos 2 (Motor de decisiones) y 3 (Agente de notificaciones) se exponen mediante una API desarrollada con FastAPI.

Para iniciar el servidor de desarrollo, ejecutar desde el directorio raíz del proyecto:

```bash
uv run fastapi dev app/main.py
```

Una vez iniciado, la API estará disponible localmente en:

```text
http://localhost:8000
```

La documentación interactiva de los endpoints estará disponible en:

```text
http://localhost:8000/docs
```

Desde esta interfaz se pueden consultar y probar los endpoints disponibles para los módulos 2 y 3.

## Módulo 1: Análisis exploratorio de datos operacionales

### Descripción

Este módulo contiene el análisis exploratorio y procesamiento de los datos operacionales utilizados en el proyecto.

A través de notebooks de Jupyter se realiza la exploración, limpieza, transformación y análisis de los datos, con el propósito de identificar patrones de comportamiento operacional y generar información que sirva como insumo para el motor de decisiones del Módulo 2.

### Tecnologías utilizadas

- Python.
- Jupyter Notebook.
- Pandas.
- NumPy.
- Matplotlib.
- Seaborn.

### Requisitos previos

- Python instalado.
- [uv](https://docs.astral.sh/uv/) instalado.
- Visual Studio Code o Jupyter Notebook.
- Extensiones de Python y Jupyter (si se utiliza Visual Studio Code).

### Configuración del kernel de Jupyter

Para ejecutar los notebooks utilizando el entorno virtual del proyecto:

1. Abrir el notebook correspondiente (`.ipynb`) en Visual Studio Code.
2. Seleccionar la opción **Select Kernel**, ubicada en la parte superior derecha.
3. Seleccionar el entorno virtual creado por `uv`.
4. Verificar que el kernel corresponda al entorno del proyecto y que tenga instaladas las dependencias necesarias.

### Ejecución del análisis

Una vez configurado el entorno:

1. Abrir el notebook correspondiente al análisis.
2. Seleccionar el kernel configurado.
3. Ejecutar las celdas en orden, desde el inicio hasta el final.

Se recomienda ejecutar todas las celdas para reproducir el procesamiento y las visualizaciones generadas durante el análisis.

### Estructura del módulo

```text
modulo1_diagnostico/
│
├── notebooks/
│   └── insights.ipynb
│
└── README.md
```

### Consideraciones

- Los notebooks deben ejecutarse utilizando el entorno virtual del proyecto.
- Verificar que los archivos de datos requeridos se encuentren en las rutas configuradas dentro del notebook.
- La ejecución debe realizarse en orden para garantizar que las variables y transformaciones estén disponibles.
- Los resultados pueden variar si se modifican los datos de entrada o las configuraciones del análisis.

## Módulo 2: Motor de decisiones y análisis forecast

### Descripción

Este módulo implementa un motor de decisiones encargado de evaluar las condiciones operacionales de una zona e identificar posibles escenarios de riesgo.

Para realizar el análisis, integra información operacional y condiciones climáticas, particularmente la precipitación, con el propósito de identificar situaciones que puedan afectar el equilibrio entre la demanda de pedidos y la disponibilidad de repartidores.

A partir de esta información, el motor genera resultados que permiten identificar el nivel de riesgo operacional y proporcionar recomendaciones para la toma de decisiones.

El módulo está desarrollado en Python y se expone mediante una API REST construida con FastAPI.

### Funcionamiento

El flujo general del módulo comprende las siguientes etapas:

1. Recibir la solicitud de análisis para una zona determinada.
2. Obtener las coordenadas geográficas de la zona.
3. Consultar la información climática correspondiente.
4. Procesar la información operacional y climática.
5. Evaluar las condiciones de riesgo mediante el motor de decisiones.
6. Generar el resultado del análisis para la zona consultada.
7. Retornar la respuesta mediante la API.

### Tecnologías usadas

- Python.
- FastAPI.
- Pandas.
- Shapely.
- Open-Meteo API (información climática).

### Requisitos previos

- Python 3.10 o superior (ajustar según la versión utilizada).
- Acceso a los datos operacionales requeridos por el motor.
- Conexión a Internet para consultar la información climática.
- Dependencias del proyecto instaladas.

### Consumo del servicio mediante API

El motor de decisiones puede consumirse directamente mediante una solicitud HTTP, sin necesidad de utilizar el agente de notificaciones del Módulo 3.

#### Endpoint

```bash
POST http://localhost:8000/decision/create
```

#### Parámetros de entrada (body)

La solicitud debe enviarse en formato JSON:

```bash
{
    "zone": "Carretera Nacional",
    "source": "historical",
    "current_time": "2024-03-25T10:00:00-06:00"
}
```

#### Descripción de los parámetros

| Parámetro | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| `zone` | String | Sí | Nombre de la zona para la cual se desea realizar el análisis de riesgo operacional. |
| `source` | String | Sí | Indica el origen temporal de la consulta. Permite diferenciar entre consultas en tiempo real (`realtime`) e históricas (`historical`). |
| `current_time` | String (ISO 8601) | No | Fecha y hora de referencia para realizar el análisis histórico. Debe incluir el desplazamiento horario correspondiente. Si se omite, se utiliza la fecha y hora actual. |

#### Consideraciones

- Cuando source es historical, se debe proporcionar current_time para consultar las condiciones correspondientes a una fecha específica.
- Cuando source es realtime, se puede omitir current_time y el motor utilizará la fecha y hora actuales.
- La fecha debe utilizar el formato ISO 8601, incluyendo el desplazamiento horario.

#### Ejemplo de consumo

Se puede probar el servicio utilizando herramientas como Postman o mediante una solicitud HTTP.

```
curl -X POST "http://localhost:8000/decision/create" \
-H "Content-Type: application/json" \
-d '{
    "zone": "Carretera Nacional",
    "source": "historical",
    "current_time": "2024-03-25T10:00:00-06:00"
}'
```

## Módulo 3: Agente inteligente de notificaciones

### Descripción

Este módulo implementa un agente inteligente encargado de comunicar las alertas operacionales generadas por el motor de decisiones del Módulo 2.

El agente recibe información estructurada sobre las condiciones operacionales de una zona, incluyendo el nivel de riesgo, el comportamiento esperado del indicador operacional, los incentivos recomendados y las condiciones climáticas asociadas.

Mediante un modelo de lenguaje (LLM), transforma esta información en mensajes claros y contextualizados, que posteriormente son enviados a través de Telegram.

Su funcionamiento se basa en la siguiente secuencia:

- Recibe una solicitud para revisar una zona.
- Ejecuta una herramienta para consultar el motor de decisiones del Módulo 2.
- Analiza el resultado obtenido.
- Según las condiciones identificadas, ejecuta la herramienta de envío de notificaciones a Telegram.
- Retorna una respuesta indicando el resultado de la operación.

### Arquitectura y funcionamiento

El flujo de ejecución del agente es el siguiente:

```mermaid
flowchart TD
    A[Cliente / Usuario] --> B[FastAPI]
    B --> C[Agente de notificaciones]
    C --> D[Tool: Consultar motor de decisiones]
    D --> E[Módulo 2: Motor de decisiones]
    E --> F[Resultado del análisis de riesgo]
    F --> C
    C --> G{¿Se requiere notificación?}
    G -->|Sí| H[Tool: Enviar notificación]
    H --> I[Telegram Bot API]
    I --> J[Grupo de Telegram]
    G -->|No| K[Retornar respuesta]
    J --> K
    K --> B
```

#### Herramientas del agente

| Herramienta | Descripción |
|---|---|
| `check_engine_warning` | Consulta el motor de decisiones del Módulo 2 para obtener el análisis de riesgo operacional de una zona. |
| `send_notification_telegram` | Envía una notificación con los resultados del análisis de riesgo al grupo de Telegram configurado. |

### Tecnologías utilizadas

- Python.
- FastAPI.
- LangChain (agente y herramientas).
- Modelo de lenguaje (LLM).
- Telegram Bot API.

### Requisitos previos

- Python 3.10 o superior (ajustar a la versión utilizada).
- Acceso al servicio del Módulo 2.
- API Key del proveedor del modelo de lenguaje.
- Bot de Telegram configurado.
- Identificador del grupo de Telegram.

### Variables de entorno

Para configurar las variables de entorno, se debe copiar el archivo `.env`.template y renombrarlo como `.env`, eliminando la extensión `.template`. Posteriormente, se deben completar las variables con las credenciales correspondientes.

| Variable de entorno | Descripción |
|---|---|
| `CODE_MODEL_LLM` | Identifica el modelo de lenguaje de Google que utilizará el agente para procesar las solicitudes y decidir qué herramientas ejecutar. |
| `GOOGLE_API_KEY` | Clave de autenticación para acceder a los servicios de modelos de lenguaje de Google. |
| `TELEGRAM_BOT_TOKEN` | Token de autenticación del bot de Telegram utilizado para enviar las notificaciones. |
| `TELEGRAM_CHAT_ID` | Identificador del grupo o chat de Telegram al que se enviarán las notificaciones. |

### Consumo del servicio mediante API

El agente de notificaciones se expone mediante un servicio REST desarrollado con FastAPI.

#### Endpoint:

```bash
POST http://localhost:8000/notification-agent/chat
```

#### Parámetros de entrada (Body)

La solicitud debe enviarse en formato JSON:

```bash
{
    "input_user": "Consulta el proceso con la zona Carretera Nacional",
    "thread_id": "test-02",
    "source": "historical",
    "current_time": "2024-03-25T10:00:00-06:00"
}
```

#### Descripción de los parámetros

| Parámetro | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| `input_user` | String | Sí | Mensaje o instrucción que recibe el agente para iniciar la consulta de una zona. |
| `thread_id` | String | Sí | Identificador de la conversación o sesión del agente. |
| `source` | String | Sí | Indica el origen de la consulta. Permite diferenciar entre consultas en tiempo real (`realtime`) e históricas (`historical`). |
| `current_time` | String (ISO 8601) | No | Fecha y hora de referencia para realizar consultas históricas. Debe incluir el desplazamiento horario correspondiente. Si se omite, se utiliza la fecha y hora actual. |

#### Consideraciones

- Cuando source es `historical`, se debe proporcionar current_time para consultar las condiciones correspondientes a una fecha específica.

- Cuando source es `realtime`, se puede omitir current_time y el motor de decisiones utilizará la fecha y hora actuales.

- El parámetro `current_time` debe utilizar el formato ISO 8601, por ejemplo: 2024-03-25T10:00:00-06:00.

### Ejemplo de consumo

Se puede consumir el servicio utilizando herramientas como Postman o mediante una solicitud HTTP.

```
curl -X POST "http://localhost:8000/notification-agent/chat" \
-H "Content-Type: application/json" \
-d '{
    "input_user": "Consulta el proceso con la zona Carretera Nacional",
    "thread_id": "test-02",
    "source": "historical",
    "current_time": "2024-03-25T10:00:00-06:00"
}'
```

### Configuración del bot de Telegram

Para recibir las notificaciones generadas por el agente, es necesario crear un bot de Telegram y configurar un grupo donde se publicarán las alertas.

#### Crear el bot de Telegram

1. Abrir Telegram y buscar el usuario [@BotFather](https://t.me/BotFather).
2. Iniciar una conversación y enviar el comando `/newbot`.
3. Asignar un nombre al bot.
4. Definir un nombre de usuario único que termine en `bot`.
5. BotFather generará un **Token de acceso**. Copiarlo y guardarlo, ya que se utilizará para configurar la variable `TELEGRAM_BOT_TOKEN`.

#### Crear el grupo de notificaciones

1. Crear un grupo de Telegram donde se recibirán las alertas.
2. Agregar el bot creado anteriormente como miembro del grupo.
3. Verificar que el bot tenga permisos para enviar mensajes.

#### Obtener el ID del grupo

Para obtener el identificador del grupo:

1. Enviar un mensaje en el grupo donde se encuentra agregado el bot.
2. Abrir la siguiente dirección en el navegador, reemplazando `TOKEN` por el token obtenido de BotFather: `https://api.telegram.org/botTOKEN/getUpdates`
3. Buscar el campo `chat` dentro de la respuesta JSON y localizar el atributo `id` correspondiente al grupo.

El identificador generalmente es un número negativo para los grupos de Telegram.

#### Configurar las variables de entorno

Una vez obtenidos el token y el identificador del grupo, agregarlos al archivo `.env`:

```env
TELEGRAM_BOT_TOKEN=token_obtenido_de_botfather
TELEGRAM_CHAT_ID=id_del_grupo
```

Con esta configuración, el agente podrá utilizar Telegram Bot API para enviar las notificaciones al grupo establecido.

#   r a p p i - c a s e  
 