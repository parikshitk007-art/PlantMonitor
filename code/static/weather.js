function getWeatherDescription(code) {
    if (code === 0) return "☀️ Clear sky";
    if (code <= 3) return "☁️ Cloudy";
    if (code <= 48) return "🌫️ Fog";
    if (code <= 57) return "🌦️ Drizzle";
    if (code <= 67) return "🌧️ Rain";
    if (code <= 77) return "❄️ Snow";
    if (code <= 82) return "🌦️ Rain showers";
    if (code <= 86) return "❄️ Snow showers";
    if (code <= 99) return "⛈️ Thunderstorm";

    return "Unknown";
}


async function getWeather() {

    const response = await fetch("/weather");

    const data = await response.json();

    // Current weather
    document.getElementById("weather-temperature").textContent =
        data.current.temperature_2m;

    document.getElementById("weather-humidity").textContent =
        data.current.relative_humidity_2m;

    document.getElementById("weather-rain").textContent =
        data.current.precipitation;

    document.getElementById("weather-wind").textContent =
        data.current.wind_speed_10m;

    document.getElementById("weather-condition").textContent =
        getWeatherDescription(data.current.weather_code);


    // 5-day forecast
    const forecast = document.getElementById("forecast");

    for (let i = 0; i < 5; i++) {

        const date = new Date(data.daily.time[i]);

        let dayName;

        if (i === 0) {
            dayName = "Today";
        } else {
            dayName = date.toLocaleDateString("en-US", {
                weekday: "short"
            });
        }

        const card = document.createElement("div");
        card.className = "forecast-card";

        card.innerHTML = `
            <h3>${dayName}</h3>
            <p>🌡️ ${data.daily.temperature_2m_max[i]}°C</p>
            <p>🌧️ ${data.daily.precipitation_sum[i]} mm</p>
            <p>${getWeatherDescription(data.daily.weather_code[i])}</p>
        `;

        forecast.appendChild(card);
    }
}

getWeather();