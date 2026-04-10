# README.md

# 🌤️ App del Clima

Aplicación web desarrollada con **Python (Flask), HTML, CSS y JavaScript**, que permite consultar el clima actual y el pronóstico de los próximos 5 días de una ciudad ingresada por el usuario.

La aplicación consume la API pública de **Open-Meteo** en dos pasos:

1. Geocodificación de la ciudad para obtener latitud y longitud.
2. Consulta de clima actual y pronóstico extendido.

---

# 🚀 Tecnologías utilizadas

* Python 3
* Flask
* Flask-CORS
* Requests
* Python-dotenv
* JavaScript (Fetch API)
* HTML5
* CSS3
* Pytest (testing backend)

---

# 📁 Estructura del proyecto

```text
app-clima/
├── backend/
│   ├── app.py
│   ├── routes/
│   ├── services/
│   └── tests/
├── frontend/
│   ├── index.html
│   ├── js/
│   └── css/
├── .env.example
├── requirements.txt
└── README.md
```

---

# ⚙️ Instalación

## 1️⃣ Clonar el repositorio

```bash
git clone <URL_DEL_REPO>
cd app-clima
```

## 2️⃣ Crear entorno virtual (opcional pero recomendado)

```bash
python -m venv venv
venv\Scripts\activate
```

## 3️⃣ Instalar dependencias

```bash
pip install -r requirements.txt
```

## 4️⃣ Configurar variables de entorno

Crear archivo `.env` en la raíz:

```env
FLASK_PORT=5000
FLASK_DEBUG=True
```

También puedes usar `.env.example` como referencia.

---

# ▶️ Ejecución

## 🔵 Backend (Flask)

Desde la raíz del proyecto:

```bash
python -m backend.app
```

Servidor disponible en:

```text
http://127.0.0.1:5000
```

## 🟢 Frontend

Desde la carpeta `frontend`:

```bash
python -m http.server 5500
```

Abrir en navegador:

```text
http://127.0.0.1:5500
```

---

# 🧪 Ejecución de pruebas

## Backend (pytest)

```bash
python -m pytest
```

## Frontend

Los tests se ejecutan automáticamente desde `test.js` y pueden revisarse en la consola del navegador (DevTools).

---

# 🧑‍💻 Guía de uso

1. Escribe el nombre de una ciudad.
2. Haz clic en **Consultar**.
3. La aplicación mostrará:

   * Ciudad encontrada
   * Temperatura actual
   * Descripción del clima
   * Pronóstico de los próximos 5 días

---

# 📸 Ejemplo de resultado

```text
📍 Medellín
🌡️ Temperatura: 25°C
☁️ Estado: Parcialmente nublado

📅 Pronóstico 5 días
2026-04-08 → Max: 26°C / Min: 18°C
2026-04-09 → Max: 25°C / Min: 17°C
...
```

---

# ✅ Funcionalidades

* 🔍 Búsqueda de clima por ciudad
* 🌍 Geocodificación con Open-Meteo
* 🌡️ Consulta de clima actual
* 📅 Pronóstico de 5 días automático
* ⚠️ Validación de campo vacío
* ❌ Manejo de ciudad no encontrada
* 🔤 Soporte para mayúsculas, minúsculas y acentos
* 🌐 Manejo de errores de red y servidor
* 🎨 Render dinámico en HTML
* 🔒 Configuración con variables de entorno
* 🌍 Soporte CORS para desarrollo frontend/backend

---

# 🧪 Testing implementado

## Backend

* Ciudad válida
* Ciudad inválida
* Campo vacío
* Pronóstico válido
* Pronóstico ciudad inválida
* Caracteres especiales
* Inputs largos
* Ciudades con espacios

## Frontend

* Fetch de clima actual
* Fetch de pronóstico
* Validación de input vacío
* Render de clima actual
* Render de pronóstico
* Manejo de errores HTTP
* Casos límite

---

# 🔮 Mejoras futuras

* Diseño responsive más avanzado
* Iconos dinámicos según el estado del clima
* Historial de búsquedas
* Selección de varias ciudades sugeridas
* Despliegue en Render / Netlify
* Modo oscuro
* Tests con mocks de API

---

# 📄 Licencia

Este proyecto puede distribuirse bajo licencia MIT (o la licencia elegida por la autora).

Dependencias de terceros:

* Flask — BSD-3-Clause
* Flask-CORS — MIT
* Requests — Apache 2.0
* Pytest — MIT
* python-dotenv — BSD-3-Clause

Estas licencias permiten uso personal, académico y comercial.

---

# 🤖 Créditos y asistencia de IA

Este proyecto fue desarrollado por Angie Alarcon como práctica de desarrollo web full stack.

Durante el proceso se utilizó asistencia de inteligencia artificial de ChatGPT (OpenAI) como herramienta de apoyo para:

* definir la arquitectura del proyecto,
* orientar la integración entre frontend y backend,
* resolver errores técnicos,
* proponer mejoras de código,
* generar pruebas,
* documentar la aplicación.

La implementación, ajustes, pruebas y validación final fueron realizados por la autora.

---

# 🔒 Seguridad y privacidad

Esta aplicación:

* no almacena datos personales,
* no guarda historial de búsquedas,
* no recopila ubicación exacta del usuario,
* no utiliza claves de API sensibles,
* solo procesa la ciudad ingresada manualmente.

La API de Open-Meteo es pública y no requiere autenticación para este proyecto.

---

# 📌 Notas

* Los errores `400 BAD REQUEST` para ciudades inválidas son esperados.
* El error de `favicon.ico` no afecta el funcionamiento.
* Ejecuta siempre el backend como módulo:

```bash
python -m backend.app
```

---

