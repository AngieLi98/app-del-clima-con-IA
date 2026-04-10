import os
from dotenv import load_dotenv
from flask import Flask
from flask_cors import CORS
from backend.routes.weather import weather_bp

# Cargar variables del archivo .env
load_dotenv()

app = Flask(__name__)

# Permitir peticiones desde el frontend en desarrollo
CORS(app, resources={r"/api/*": {"origins": "http://127.0.0.1:5500"}})

app.register_blueprint(weather_bp, url_prefix="/api")

if __name__ == "__main__":
    port = int(os.getenv("FLASK_PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "False") == "True"

    app.run(debug=debug, port=port)

"""
Aplicación principal de Flask para la App del Clima.

Este archivo inicializa el servidor Flask y registra las rutas
relacionadas con la consulta del clima.

Módulos utilizados:
- Flask: framework web
- weather_bp: blueprint con las rutas del clima

Uso:
    Ejecutar el servidor desde la raíz del proyecto:

    python -m backend.app

Servidor disponible en:
    http://127.0.0.1:5000
"""