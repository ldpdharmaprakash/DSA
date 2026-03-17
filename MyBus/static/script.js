/* ---------------- DRIVER SCRIPT ---------------- */

function startTracking() {
    if (!navigator.geolocation) {
        alert("Geolocation not supported");
        return;
    }

    navigator.geolocation.watchPosition(
        position => {
            fetch("/update_location", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    lat: position.coords.latitude,
                    lng: position.coords.longitude
                })
            });

            document.getElementById("status").innerText =
                "Location sent: " +
                position.coords.latitude.toFixed(5) + ", " +
                position.coords.longitude.toFixed(5);
        },
        error => {
            alert("Please allow location access");
        },
        {
            enableHighAccuracy: true,
            maximumAge: 0,
            timeout: 5000
        }
    );
}

/* ---------------- ADMIN SCRIPT ---------------- */

var map;
var markers = {};

function initMap() {
    map = L.map("map").setView([11.0168, 76.9558], 12);

    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution: "© OpenStreetMap"
    }).addTo(map);

    loadBuses();
    setInterval(loadBuses, 5000);
}

function loadBuses() {
    fetch("/get_buses")
        .then(response => response.json())
        .then(data => {
            data.forEach(bus => {
                var busId = bus[0];
                var lat = bus[1];
                var lng = bus[2];

                if (markers[busId]) {
                    markers[busId].setLatLng([lat, lng]);
                } else {
                    markers[busId] = L.marker([lat, lng])
                        .addTo(map)
                        .bindPopup("Bus ID: " + busId);
                }
            });
        });
}
