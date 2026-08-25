// ============================================================
// WEATHER DESCRIPTION
// ============================================================

function getWeatherDescription(code) {

    if (code === 0) return "Clear sky";
    if (code <= 3) return "Cloudy";
    if (code <= 48) return "Fog";
    if (code <= 57) return "Drizzle";
    if (code <= 67) return "Rain";
    if (code <= 77) return "Snow";
    if (code <= 82) return "Rain showers";
    if (code <= 86) return "Snow showers";
    if (code <= 99) return "Thunderstorm";

    return "Unknown";
}


// ============================================================
// LOAD WEATHER DATA
// ============================================================

async function getWeather() {

    try {

        const response = await fetch("/weather", {
            cache: "no-store"
        });

        if (!response.ok) {
            throw new Error(
                "Weather request failed: " + response.status
            );
        }

        const data = await response.json();

        console.log("Weather data:", data);


        // ====================================================
        // CURRENT WEATHER
        // ====================================================

        document.getElementById("weather-temperature").textContent =
            data.current.temperature_2m;

        document.getElementById("weather-humidity").textContent =
            data.current.relative_humidity_2m;

        document.getElementById("weather-rain").textContent =
            data.current.precipitation;

        document.getElementById("weather-wind").textContent =
            data.current.wind_speed_10m;

        document.getElementById("weather-condition").textContent =
            getWeatherDescription(
                data.current.weather_code
            );


        // ====================================================
        // 5-DAY FORECAST
        // ====================================================

        const forecast =
            document.getElementById("forecast");

        // Clear previous forecast cards
        forecast.innerHTML = "";


        for (let i = 0; i < 5; i++) {

            const date =
                new Date(data.daily.time[i]);

            let dayName;

            if (i === 0) {

                dayName = "Today";

            } else {

                dayName =
                    date.toLocaleDateString(
                        "en-US",
                        {
                            weekday: "short"
                        }
                    );
            }


            const card =
                document.createElement("div");

            card.className =
                "forecast-card";


            card.innerHTML = `
                <h3>${dayName}</h3>

                <p>
                    ${data.daily.temperature_2m_max[i]}°C
                    / 
                    ${data.daily.temperature_2m_min[i]}°C
                </p>

                <p>
                    ${data.daily.precipitation_sum[i]} mm
                </p>

                <p>
                    ${getWeatherDescription(
                        data.daily.weather_code[i]
                    )}
                </p>
            `;


            forecast.appendChild(card);
        }

    }

    catch (error) {

        console.error(
            "Weather loading failed:",
            error
        );

        document.getElementById(
            "weather-temperature"
        ).textContent = "--";

        document.getElementById(
            "weather-humidity"
        ).textContent = "--";

        document.getElementById(
            "weather-rain"
        ).textContent = "--";

        document.getElementById(
            "weather-wind"
        ).textContent = "--";

        document.getElementById(
            "weather-condition"
        ).textContent =
            "Weather unavailable";
    }
}


// ============================================================
// INITIAL LOAD
// ============================================================

getWeather();