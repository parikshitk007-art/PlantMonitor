async function getSensors() {
    const response = await fetch("/sensors", {
    cache: "no-store"
});

    const data = await response.json();

    console.log(data);

    document.getElementById("temperature").textContent = data.temperature;
    document.getElementById("humidity").textContent = data.humidity;
    document.getElementById("soilmoisture").textContent = data.soil_moisture;
}

async function getHealth() {
    const response = await fetch("/health", {
        cache: "no-store"
    });

    const data = await response.json();

    document.getElementById("plant-health").textContent =
        data.status + " (" + data.confidence + "% confidence)";
}
getSensors();
getHealth();

setInterval(() => {
    console.log("TICK");
    getSensors();
}, 3000);

function refreshImage() {

    const image = document.getElementById("plant-image");

    image.src = "/camera/latest?t=" + Date.now();

    image.onload = function () {
        document.getElementById("camera-status").textContent =
            "Camera Online";
    };

    image.onerror = function () {
        document.getElementById("camera-status").textContent =
            "Camera Offline";
    };
}

