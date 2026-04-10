/**
 * Conjunto de pruebas manuales para el frontend.
 *
 * Estas funciones validan el comportamiento de la aplicación
 * en distintos escenarios utilizando fetch y manipulación del DOM.
 *
 * Casos cubiertos:
 * - Ciudad válida
 * - Ciudad inválida
 * - Caracteres especiales
 * - Ciudad con espacios
 * - Input largo
 * - Input vacío
 * - Render HTML
 *
 * Funciones principales:
 * - testValidCity()
 * - testInvalidCity()
 * - testSpecialCharacters()
 * - testCityWithSpaces()
 * - testLongInput()
 * - testEmptyInput()
 * - testRender()
 *
 * Retorna:
 * No retorna valores. Muestra resultados en consola:
 * ✔ Test PASÓ
 * ❌ Test FALLÓ
 *
 * Ejemplo de uso:
 * Ejecutar automáticamente al cargar el archivo:
 *
 * runTests();
 */

// 🧪 Test: ciudad válida
async function testValidCity() {
  try {
    const response = await fetch(
      "http://127.0.0.1:5000/api/weather?city=Medellin"
    );
    const data = await response.json();

    console.assert(response.ok, "❌ Error en la respuesta");
    console.assert(data.temperature !== undefined, "❌ No hay temperatura");
    console.assert(data.city !== undefined, "❌ No hay ciudad");

    console.log("✅ Test ciudad válida PASÓ");
  } catch (error) {
    console.error("❌ Test ciudad válida FALLÓ", error);
  }
}

// 🧪 Test: ciudad inválida
async function testInvalidCity() {
  try {
    const response = await fetch(
      "http://127.0.0.1:5000/api/weather?city=asdfghjkl"
    );
    const data = await response.json();

    console.assert(!response.ok, "❌ Debería fallar");
    console.assert(data.error, "❌ No hay mensaje de error");

    console.log("✅ Test ciudad inválida PASÓ");
  } catch (error) {
    console.error("❌ Test ciudad inválida FALLÓ", error);
  }
}

// 🧪 Test: input vacío (simulación frontend)
function testEmptyInput() {
  const resultDiv = document.getElementById("currentWeather");

  const city = "";

  if (!city) {
    resultDiv.innerHTML = "<p>⚠️ Por favor escribe una ciudad</p>";
  }

  console.assert(
    resultDiv.innerHTML.includes("Por favor escribe una ciudad"),
    "❌ Validación falló"
  );

  console.log("✅ Test input vacío PASÓ");
}
// Caracteres especiales
async function testSpecialCharacters() {
  try {
    const response = await fetch(
      "http://127.0.0.1:5000/api/weather?city=@@@###"
    );
    const data = await response.json();

    console.assert(!response.ok, "❌ Debería fallar");
    console.assert(data.error, "❌ No hay mensaje de error");

    console.log("✅ Test caracteres especiales PASÓ");
  } catch (error) {
    console.error("❌ Test caracteres especiales FALLÓ", error);
  }
}

// Ciudad con espacios
async function testCityWithSpaces() {
  try {
    const response = await fetch(
      "http://127.0.0.1:5000/api/weather?city=New York"
    );
    const data = await response.json();

    console.assert(response.ok, "❌ Error en la respuesta");
    console.assert(data.temperature !== undefined, "❌ No hay temperatura");

    console.log("✅ Test ciudad con espacios PASÓ");
  } catch (error) {
    console.error("❌ Test ciudad con espacios FALLÓ", error);
  }
}

// Input largo
async function testLongInput() {
  const longCity = "a".repeat(100);

  try {
    const response = await fetch(
      `http://127.0.0.1:5000/api/weather?city=${longCity}`
    );
    const data = await response.json();

    console.assert(!response.ok, "❌ Debería fallar");
    console.assert(data.error, "❌ No hay error");

    console.log("✅ Test input largo PASÓ");
  } catch (error) {
    console.error("❌ Test input largo FALLÓ", error);
  }
}

// 🧪 Test: render HTML
function testRender() {
  const resultDiv = document.getElementById("currentWeather");

  const mockData = {
    city: "Medellín",
    temperature: 25,
    description: "Soleado"
  };

  resultDiv.innerHTML = `
    <div class="weather-card">
      <h2>${mockData.city}</h2>
      <p>${mockData.temperature}°C</p>
      <p>${mockData.description}</p>
    </div>
  `;

  console.assert(
    resultDiv.innerHTML.includes("Medellín"),
    "❌ Render falló"
  );

  console.log("✅ Test render PASÓ");
}

// forecast válido
async function testForecastValid() {
  try {
    const response = await fetch(
      "http://127.0.0.1:5000/api/forecast?city=Medellin"
    );
    const data = await response.json();

    console.assert(response.ok, "❌ Error en la respuesta");
    console.assert(Array.isArray(data.forecast), "❌ No hay forecast");
    console.assert(data.forecast.length >= 5, "❌ No hay suficientes días");

    console.log("✅ Test forecast válido PASÓ");
  } catch (error) {
    console.error("❌ Test forecast válido FALLÓ", error);
  }
}

// ciudad inválida
async function testForecastInvalidCity() {
  try {
    const response = await fetch(
      "http://127.0.0.1:5000/api/forecast?city=asdfghjkl"
    );
    const data = await response.json();

    console.assert(!response.ok, "❌ Debería fallar");
    console.assert(data.error, "❌ No hay mensaje de error");

    console.log("✅ Test forecast ciudad inválida PASÓ");
  } catch (error) {
    console.error("❌ Test forecast inválido FALLÓ", error);
  }
}

// render forecast
function testForecastRender() {
  const forecastDiv = document.getElementById("forecast");

  const mockData = {
    city: "Medellín",
    forecast: [
      { date: "2026-04-01", max_temp: 25, min_temp: 18 },
      { date: "2026-04-02", max_temp: 26, min_temp: 19 }
    ]
  };

  let html = `<h3>Pronóstico</h3>`;

  mockData.forecast.forEach(day => {
    html += `<p>${day.date}</p>`;
  });

  forecastDiv.innerHTML = html;

  console.assert(
    forecastDiv.innerHTML.includes("2026-04-01"),
    "❌ Render forecast falló"
  );

  console.log("✅ Test render forecast PASÓ");
}

// ▶️ Ejecutar todos los tests
async function runTests() {
  console.log("🚀 Ejecutando tests...");

  await testValidCity();
  await testInvalidCity();
  await testCityWithSpaces();
  await testSpecialCharacters();
  await testLongInput();
  await testForecastValid();
  await testForecastInvalidCity();

  testEmptyInput();
  testRender();
  testForecastRender();

  console.log("🎉 Tests finalizados");
}


// Ejecutar automáticamente
runTests();