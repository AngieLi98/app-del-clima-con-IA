import requests

"""
Servicio para obtener datos meteorológicos desde la API de Open-Meteo.

Este módulo contiene la lógica para:
1. Obtener coordenadas (latitud y longitud) usando geocoding.
2. Consultar el clima actual basado en esas coordenadas.

Funciones principales:
    get_weather_by_city(city: str)

Parámetros:
    city (str): Nombre de la ciudad.

Retorna:
    dict:
        {
            "city": str,
            "temperature": float,
            "description": str
        }

Errores:
    - Retorna None o lanza excepción si la ciudad no existe
      o si la API falla.

Ejemplo de uso:
    weather = get_weather_by_city("Medellin")

    print(weather)
    # {
    #   "city": "Medellín",
    #   "temperature": 25,
    #   "description": "Parcialmente nublado"
    # }
"""

def get_weather_by_city(city):
    # ✅ Validación de entrada
    if not city or city.strip() == "":
        return {"error": "Debes ingresar un nombre de ciudad válido"}

    try:
        # 1. Geocoding (obtener lat/lon)
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
        geo_response = requests.get(geo_url, timeout=5)
        geo_data = geo_response.json()

        if "results" not in geo_data or len(geo_data["results"]) == 0:
            return {"error": "Ciudad no encontrada. Verifica el nombre"}

        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]
        city_name = geo_data["results"][0]["name"]

        # 2. Clima actual
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather_response = requests.get(weather_url, timeout=5)
        weather_data = weather_response.json()

        if "current_weather" not in weather_data:
            return {"error": "No se pudo obtener el clima"}

        temperature = weather_data["current_weather"]["temperature"]
        weather_code = weather_data["current_weather"]["weathercode"]

        # Traducción simple
        weather_descriptions = {
            0: "Cielo despejado",

            1: "Mayormente despejado",
            2: "Parcialmente nublado",
            3: "Nublado",

            45: "Niebla",
            48: "Niebla con escarcha",

            51: "Llovizna ligera",
            53: "Llovizna moderada",
            55: "Llovizna intensa",

            56: "Llovizna helada ligera",
            57: "Llovizna helada intensa",

            61: "Lluvia ligera",
            63: "Lluvia moderada",
            65: "Lluvia fuerte",

            66: "Lluvia helada ligera",
            67: "Lluvia helada fuerte",

            71: "Nevada ligera",
            73: "Nevada moderada",
            75: "Nevada intensa",

            77: "Granizo fino",

            80: "Chubascos ligeros",
            81: "Chubascos moderados",
            82: "Chubascos fuertes",

            85: "Nevadas ligeras",
            86: "Nevadas fuertes",

            95: "Tormenta eléctrica",
            96: "Tormenta con granizo ligero",
            99: "Tormenta con granizo fuerte"
        }

        description = weather_descriptions.get(weather_code, "Condición climática no disponible")

        return {
            "city": city_name,
            "temperature": temperature,
            "description": description
        }

    except requests.exceptions.Timeout:
        return {"error": "La API tardó demasiado en responder"}
    except requests.exceptions.RequestException:
        return {"error": "Error de conexión con la API"}
    except Exception:
        return {"error": "Error inesperado en el servidor"}
    

def get_5_day_forecast(city):
    """
    Obtiene el pronóstico del clima para 5 días usando Open-Meteo.

    Parámetros:
        city (str): Nombre de la ciudad.

    Retorna:
        dict:
            {
                "city": str,
                "forecast": [
                    {
                        "date": str,
                        "max_temp": float,
                        "min_temp": float
                    }
                ]
            }

    Ejemplo:
        get_5_day_forecast("Medellin")
    """

    # 1️⃣ Geocoding
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
    geo_response = requests.get(geo_url).json()

    if "results" not in geo_response:
        return {"error": "Ciudad no encontrada"}

    lat = geo_response["results"][0]["latitude"]
    lon = geo_response["results"][0]["longitude"]
    city_name = geo_response["results"][0]["name"]

    # 2️⃣ Forecast 5 días
    weather_url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        f"&daily=temperature_2m_max,temperature_2m_min"
        f"&timezone=auto"
    )

    weather_response = requests.get(weather_url).json()

    daily = weather_response.get("daily", {})

    forecast = []

    for i in range(5):
        forecast.append({
            "date": daily["time"][i],
            "max_temp": daily["temperature_2m_max"][i],
            "min_temp": daily["temperature_2m_min"][i]
        })

    return {
        "city": city_name,
        "forecast": forecast
    }