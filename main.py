from flask import Flask, render_template, jsonify, send_file
import random
import pandas as pd
import datetime
import io

app = Flask(__name__)

# Rangos seguros para cada métrica
DUST_SAFE_RANGE = (0, 50)       # Partículas en el aire (PM10 y PM2.5)
DUST_DANGER_THRESHOLD = 100     # Umbral de peligro para alerta
CO2_SAFE_RANGE = (0, 1000)      # Emisiones de CO2 en ppm
NOX_SAFE_RANGE = (0, 40)        # Emisiones de NOx en µg/m³
PH_SAFE_RANGE = (6.5, 8.5)      # pH en agua
NOISE_SAFE_RANGE = (0, 70)      # Ruido ambiental en dB

# Valores iniciales en el rango seguro
current_dust_level = random.uniform(*DUST_SAFE_RANGE)
current_ph_level = random.uniform(*PH_SAFE_RANGE)
current_noise_level = random.uniform(*NOISE_SAFE_RANGE)
current_co2_level = random.uniform(*CO2_SAFE_RANGE)
current_nox_level = random.uniform(*NOX_SAFE_RANGE)

# Simulación de sensores dentro de los rangos seguros
def simulate_dust_sensor():
    global current_dust_level
     # Generar un nivel de partículas de aire dentro de un rango aleatorio
    if random.random() < 0.05:  # 5% de probabilidad de generar una anormalidad peligrosa
        current_dust_level = random.uniform(DUST_DANGER_THRESHOLD, DUST_DANGER_THRESHOLD + 50)
    else:
        current_dust_level += random.uniform(-5, 5)
        current_dust_level = max(DUST_SAFE_RANGE[0], min(current_dust_level, DUST_SAFE_RANGE[1]))
    return current_dust_level

def simulate_water_sensor():
    global current_ph_level
    current_ph_level += random.uniform(-0.2, 0.2)
    current_ph_level = max(PH_SAFE_RANGE[0], min(current_ph_level, PH_SAFE_RANGE[1]))
    return current_ph_level

def simulate_noise_sensor():
    global current_noise_level
    current_noise_level += random.uniform(-3, 3)
    current_noise_level = max(NOISE_SAFE_RANGE[0], min(current_noise_level, NOISE_SAFE_RANGE[1]))
    return current_noise_level

def simulate_co2_sensor():
    global current_co2_level
    current_co2_level += random.uniform(-30, 30)
    current_co2_level = max(CO2_SAFE_RANGE[0], min(current_co2_level, CO2_SAFE_RANGE[1]))
    return current_co2_level

def simulate_nox_sensor():
    global current_nox_level
    current_nox_level += random.uniform(-2, 2)
    current_nox_level = max(NOX_SAFE_RANGE[0], min(current_nox_level, NOX_SAFE_RANGE[1]))
    return current_nox_level

# Ruta principal para el tablero de control
@app.route('/')
def dashboard():
    return render_template('dashboard.html')

# Ruta para obtener datos de los sensores en tiempo real
@app.route('/sensor-data')
def sensor_data():
    dust_level = simulate_dust_sensor()
    ph_level = simulate_water_sensor()
    noise_level = simulate_noise_sensor()
    co2_level = simulate_co2_sensor()
    nox_level = simulate_nox_sensor()
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Verificar si el nivel de partículas es peligroso
    dust_alert = dust_level >= DUST_DANGER_THRESHOLD
    
    data = {
        'dust_level': round(dust_level, 2),
        'ph_level': round(ph_level, 2),
        'noise_level': round(noise_level, 2),
        'co2_level': round(co2_level, 2),
        'nox_level': round(nox_level, 2),
        'dust_limit': DUST_SAFE_RANGE[1],
        'ph_lower_limit': PH_SAFE_RANGE[0],
        'ph_upper_limit': PH_SAFE_RANGE[1],
        'noise_limit': NOISE_SAFE_RANGE[1],
        'co2_limit': CO2_SAFE_RANGE[1],
        'nox_limit': NOX_SAFE_RANGE[1],
        'dust_alert': dust_alert,
        'alert_message': "ALERTA: Nivel peligroso de partículas detectado. Se recomienda usar mascarillas y limitar la exposición al aire libre." if dust_alert else "",
        'current_time': current_time
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
