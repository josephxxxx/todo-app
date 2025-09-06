function updateTankLevel(level) {
    document.getElementById('tank-level').innerText = `${level}%`;
    document.getElementById('water-level').style.height = `${level}%`;
}

function updateTemperature(temp) {
    document.getElementById('temperature').innerText = `${temp}°C`;
}

function updatePumpStatus(status) {
    document.getElementById('pump-status').innerText = status ? 'On' : 'Off';
}

updateTankLevel(70);
updateTemperature(26);
updatePumpStatus(true);
