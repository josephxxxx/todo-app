from flask import Flask, request, render_template
from pymavlink import mavutil
import time
app = Flask(__name__)

# Connect to the simulator
try:
    vehicle = mavutil.mavlink_connection('tcp:127.0.0.1:5760')
    vehicle.wait_heartbeat()
    print("Connected to simulator!")
except Exception as e:
    print(f"Failed to connect: {e}")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/send_coords', methods=['POST'])
def send_coords():
    lat = float(request.form['lat']) * 1e7
    lon = float(request.form['lon']) * 1e7
    alt = float(request.form['alt'])
    vehicle.mav.set_position_target_global_int_send(
        0, 0, 0, mavutil.mavlink.MAV_FRAME_GLOBAL_RELATIVE_ALT_INT,
        0b110111111000, lat, lon, alt, 0, 0, 0, 0, 0, 0, 0, 0)
    print(f"Sent coordinates: {lat/1e7}, {lon/1e7}, {alt}")
    return "Coordinates sent! Check the map."

@app.route('/command', methods=['POST'])
def command():
    cmd = request.form['cmd']
    speed = 5
    if cmd == 'forward':
        vehicle.mav.set_position_target_local_ned_send(
            0, 0, 0, mavutil.mavlink.MAV_FRAME_LOCAL_NED, 0b110111111000,
            5, 0, 0, speed, 0, 0, 0, 0, 0, 0, 0)
    elif cmd == 'backward':
        vehicle.mav.set_position_target_local_ned_send(
            0, 0, 0, mavutil.mavlink.MAV_FRAME_LOCAL_NED, 0b110111111000,
            -5, 0, 0, -speed, 0, 0, 0, 0, 0, 0, 0)
    elif cmd == 'left':
        vehicle.mav.set_position_target_local_ned_send(
            0, 0, 0, mavutil.mavlink.MAV_FRAME_LOCAL_NED, 0b110111111000,
            0, 5, 0, 0, speed, 0, 0, 0, 0, 0, 0)
    elif cmd == 'right':
        vehicle.mav.set_position_target_local_ned_send(
            0, 0, 0, mavutil.mavlink.MAV_FRAME_LOCAL_NED, 0b110111111000,
            0, -5, 0, 0, -speed, 0, 0, 0, 0, 0, 0)
    elif cmd == 'up':
        vehicle.mav.set_position_target_local_ned_send(
            0, 0, 0, mavutil.mavlink.MAV_FRAME_LOCAL_NED, 0b110111111000,
            0, 0, -5, 0, 0, -speed, 0, 0, 0, 0, 0)
    elif cmd == 'down':
        vehicle.mav.set_position_target_local_ned_send(
            0, 0, 0, mavutil.mavlink.MAV_FRAME_LOCAL_NED, 0b110111111000,
            0, 0, 5, 0, 0, speed, 0, 0, 0, 0, 0)
    elif cmd == 'stop':
        vehicle.mav.command_long_send(
            vehicle.target_system, vehicle.target_component,
            mavutil.mavlink.MAV_CMD_DO_SET_MODE, 0,
            mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED, 3, 0, 0, 0, 0, 0)
    print(f"Sent command: {cmd}")
    return f"You sent {cmd}! Check the map."

@app.route('/follow_vehicle', methods=['POST'])
def follow_vehicle():
    print("Follow Car clicked (placeholder)")
    return "Follow Car sent! Check the terminal."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)