 /**
 * Obtiene el clima de una ciudad ingresada por el usuario.
 *
 * Flujo:
 * 1. Captura el valor del input
 * 2. Valida que no esté vacío
 * 3. Realiza una petición al backend
 * 4. Muestra los resultados en el DOM
 *
 * Parámetros:
 * No recibe parámetros directamente (usa el input del DOM).
 *
 * Retorna:
 * No retorna valores. Actualiza el contenido del HTML dinámicamente.
 *
 * Manejo de errores:
 * - Input vacío
 * - Error del backend (400)
 * - Error de red
 *
 * Ejemplo de uso:
 * El usuario escribe "Medellin" en el input y hace clic en el botón:
 *
 * <button onclick="getWeather()">Consultar</button>
 */
async function getWeather() {
  const city = document.getElementById("cityInput").value.trim();
  const currentDiv = document.getElementById("currentWeather");

  if (!city) {
    currentDiv.innerHTML = "<p>⚠️ Escribe una ciudad</p>";
    return;
  }

  currentDiv.innerHTML = "<p>⏳ Cargando...</p>";

  try {
    const response = await fetch(
      `http://127.0.0.1:5000/api/weather?city=${city}`
    );

    const data = await response.json();

    if (!response.ok || data.error) {
      throw new Error(data.error);
    }

    currentDiv.innerHTML = `
      <div class="weather-card">
        <h2>📍 ${data.city}</h2>
        <p>🌡️ ${data.temperature}°C</p>
        <p>☁️ ${data.description}</p>
      </div>
    `;

    // 👇 LLAMA AUTOMÁTICAMENTE EL FORECAST
    getForecast(city);

  } catch (error) {
    currentDiv.innerHTML = `<p>❌ ${error.message}</p>`;
  }
}

async function getForecast(city) {
  const forecastDiv = document.getElementById("forecast");

  // 🔥 LIMPIAR contenido anterior
  forecastDiv.innerHTML = "";

  // ⏳ Estado de carga
  forecastDiv.innerHTML = "<p>⏳ Cargando pronóstico...</p>";

  try {
    const response = await fetch(
      `http://127.0.0.1:5000/api/forecast?city=${city}`
    );

    const data = await response.json();

    if (!response.ok || data.error) {
      throw new Error(data.error);
    }

    let html = `<h3>📅 Pronóstico 5 días</h3>`;
    html += `<div class="forecast-container">`;

    data.forecast.forEach(day => {
      html += `
        <div class="forecast-card">
          <p><strong>${day.date}</strong></p>
          <p>🌡️ Max: ${day.max_temp}°C</p>
          <p>❄️ Min: ${day.min_temp}°C</p>
        </div>
      `;
    });

    html += `</div>`;

    forecastDiv.innerHTML = html;

  } catch (error) {
    forecastDiv.innerHTML = `<p>❌ ${error.message}</p>`;
  }
}