from flask import Blueprint, request, jsonify
from backend.services.weather_service import get_weather_by_city
from backend.services.weather_service import get_5_day_forecast

weather_bp = Blueprint("weather", __name__)

"""
Módulo de rutas para el clima.

Contiene los endpoints relacionados con la consulta del clima
basado en el nombre de una ciudad.

Endpoints:
    GET /api/weather?city=<nombre_ciudad>

Parámetros:
    city (str): Nombre de la ciudad ingresado por el usuario.

Retorna:
    JSON:
        {
            "city": str,
            "temperature": float,
            "description": str
        }

Errores:
    400 - Si la ciudad está vacía o no es válida.
    500 - Error interno del servidor.

Ejemplo de uso:
    GET http://127.0.0.1:5000/api/weather?city=Medellin
"""

@weather_bp.route("/weather")
def weather():
    city = request.args.get("city")

    if not city:
        return jsonify({"error": "Debes ingresar una ciudad"}), 400

    data = get_weather_by_city(city)

    if "error" in data:
        return jsonify(data), 400

    return jsonify(data)


@weather_bp.route("/forecast", methods=["GET"])
def get_forecast():
    city = request.args.get("city")

    if not city:
        return jsonify({"error": "Debes ingresar una ciudad"}), 400

    data = get_5_day_forecast(city)

    if "error" in data:
        return jsonify(data), 400

    return jsonify(data)
