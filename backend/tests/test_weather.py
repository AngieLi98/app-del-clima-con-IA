import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

import pytest
from backend.app import app

import unicodedata

"""
Pruebas automatizadas para los endpoints del clima.

Este módulo utiliza pytest para validar el comportamiento
del backend en distintos escenarios.

Casos cubiertos:
    - Ciudad válida
    - Ciudad inválida
    - Input vacío
    - Caracteres especiales
    - Ciudad con espacios
    - Inputs largos
    - Manejo de acentos

Uso:
    Ejecutar desde la raíz del proyecto:

    python -m pytest

Ejemplo:
    pytest backend/tests/test_weather.py
"""

def normalize(text):
    return ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    ).lower()

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

# ✅ Caso: ciudad válida
def test_weather_valid_city(client):
    response = client.get("/api/weather?city=Medellin")
    data = response.get_json()

    assert response.status_code == 200
    assert "temperature" in data
    assert "city" in data

# ❌ Caso: ciudad inválida
def test_weather_invalid_city(client):
    response = client.get("/api/weather?city=asdfghjkl")
    data = response.get_json()

    assert response.status_code == 400
    assert "error" in data

# ❌ Caso: ciudad vacía
def test_weather_empty_city(client):
    response = client.get("/api/weather?city=")
    data = response.get_json()

    assert response.status_code == 400
    assert data["error"] == "Debes ingresar una ciudad"

# 🔤 Caso: mayúsculas/minúsculas
def test_weather_case_insensitive(client):
    response = client.get("/api/weather?city=medellin")
    data = response.get_json()

    assert response.status_code == 200
    assert normalize(data["city"]) == "medellin"

# Caracteres especiales
def test_weather_special_characters(client):
    response = client.get("/api/weather?city=@@@###")
    data = response.get_json()

    assert response.status_code == 400
    assert "error" in data

# Ciudad con espacios
def test_weather_city_with_spaces(client):
    response = client.get("/api/weather?city=New York")
    data = response.get_json()

    assert response.status_code == 200
    assert "temperature" in data
    assert "city" in data

# Input muy largo
def test_weather_long_input(client):
    long_city = "a" * 100

    response = client.get(f"/api/weather?city={long_city}")
    data = response.get_json()

    assert response.status_code == 400
    assert "error" in data

# Forecast válido
def test_forecast_valid(client):
    response = client.get("/api/forecast?city=Medellin")
    data = response.get_json()

    assert response.status_code == 200
    assert "forecast" in data
    assert len(data["forecast"]) >= 5

# Forecast inválido
def test_forecast_invalid_city(client):
    response = client.get("/api/forecast?city=asdfghjkl")
    data = response.get_json()

    assert response.status_code == 400
    assert "error" in data

# Forecast vacío
def test_forecast_empty_city(client):
    response = client.get("/api/forecast?city=")
    data = response.get_json()

    assert response.status_code == 400
    assert "error" in data