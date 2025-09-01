var map = L.map('map').setView([25.0330, 121.5654], 12);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);

var busMarkers = {};

function updateBuses() {
    fetch('/buses')
        .then(res => res.json())
        .then(data => {
            data.forEach(bus => {
                if (!bus.PositionLat || !bus.PositionLon) return;

                var id = bus.PlateNumb;
                var lat = bus.PositionLat;
                var lon = bus.PositionLon;

                if (busMarkers[id]) {
                    busMarkers[id].setLatLng([lat, lon]);
                } else {
                    busMarkers[id] = L.marker([lat, lon])
                        .addTo(map)
                        .bindPopup("Bus: " + id + "<br>Route: " + bus.RouteName);
                }
            });
        })
        .catch(err => console.error("取得公車資料錯誤:", err));
}

// 每 10 秒更新一次
updateBuses();
setInterval(updateBuses, 10000);
