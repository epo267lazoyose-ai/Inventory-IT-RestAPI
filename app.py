from flask import Flask, jsonify, request, render_template
from datetime import datetime

app = Flask(__name__)

# Base de datos en memoria y contador para IDs automáticos
devices = []
next_id = 1

# Ruta para servir tu interfaz visual (index.html)
@app.route('/')
def index():
    return render_template('index.html')

# --- ENDPOINTS DE LA API ---

# 1. GET /devices - Obtener todos los dispositivos
@app.route('/devices', methods=['GET'])
def get_devices():
    return jsonify(devices), 200

# 2. GET /devices/<id> - Obtener un dispositivo específico
@app.route('/devices/<int:device_id>', methods=['GET'])
def get_device(device_id):
    device = next((d for d in devices if d["id"] == device_id), None)
    if not device:
        return jsonify({"error": "Dispositivo no encontrado"}), 404
    return jsonify(device), 200

# 3. POST /devices - Crear un nuevo dispositivo
@app.route('/devices', methods=['POST'])
def create_device():
    global next_id
    data = request.get_json()
    
    # Validación: verificar que los campos no estén vacíos
    campos_requeridos = ["nombre", "tipo", "estado", "area"]
    if not data or not all(data.get(f) for f in campos_requeridos):
        return jsonify({"error": "Todos los campos son obligatorios y no deben estar vacíos"}), 400

    nuevo_dispositivo = {
        "id": next_id,
        "nombre": data["nombre"],
        "tipo": data["tipo"],
        "estado": data["estado"],
        "area": data["area"],
        "fecha_registro": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    devices.append(nuevo_dispositivo)
    next_id += 1
    return jsonify(nuevo_dispositivo), 201

# 4. PUT /devices/<id> - Actualizar un dispositivo existente
@app.route('/devices/<int:device_id>', methods=['PUT'])
def update_device(device_id):
    device = next((d for d in devices if d["id"] == device_id), None)
    if not device:
        return jsonify({"error": "No se encontró el dispositivo para actualizar"}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "No se proporcionaron datos"}), 400

    # Actualización de campos
    device["nombre"] = data.get("nombre", device["nombre"])
    device["tipo"] = data.get("tipo", device["tipo"])
    device["estado"] = data.get("estado", device["estado"])
    device["area"] = data.get("area", device["area"])
    
    return jsonify(device), 200

# 5. DELETE /devices/<id> - Eliminar un dispositivo
@app.route('/devices/<int:device_id>', methods=['DELETE'])
def delete_device(device_id):
    global devices
    device = next((d for d in devices if d["id"] == device_id), None)
    if not device:
        return jsonify({"error": "No se pudo eliminar: ID no encontrado"}), 404
    
    devices = [d for d in devices if d["id"] != device_id]
    return jsonify({"message": "Dispositivo eliminado con éxito"}), 200

if __name__ == '__main__':
    app.run(debug=True)