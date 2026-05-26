from flask import Flask, jsonify, request
import json
import datetime

app = Flask(__name__)

# --- RUTA DE PERITAJES (Versión vieja sin corregir para chocar con main) ---
# --- RUTA EXISTENTE (La que reporta el fallo en producción) ---
@app.route('/api/peritajes', methods=['POST'])
def registrar_peritaje():
    datos = request.get_json()
    
    # Bug: Guarda la placa directamente sin .upper()
    placa = datos.get('placa','') 
    
    # El Bug: Aquí se guarda la placa directamente como viene (puede venir en minúsculas)
    placa = datos.get('placa','').upper()  # Convertimos a mayúsculas para evitar problemas de formato
    
    # Simulamos que guardamos en tu archivo JSON del proyecto
    nuevo_peritaje = {
        "placa": placa,
        "fecha": str(datetime.date.today()),
        "estado": "Pendiente"
    }
<<<<<<< HEAD
    return jsonify({"mensaje": "Peritaje registrado", "datos": nuevo_peritaje}), 201


# --- EL NUEVO MÓDULO DE INVENTARIO ---
@app.route('/api/inventario', methods=['POST'])
def registrar_inventario():
    return "Inventario registrado"
=======
    
    # (Aquí iría la lógica para guardarlo en tu archivo peritajes.json)
    return jsonify({"mensaje": "Peritaje registrado", "datos": nuevo_peritaje}), 201


# --- LA NUEVA CARACTERÍSTICA (Fase 1: El código a medias) ---
@app.route('/api/inventario', methods=['GET'])
def obtener_inventario():
    # TODO: Conectar con la base de datos de repuestos
    return {"mensaje": "Trabajando en el inventario de repuestos..."}
>>>>>>> main


if __name__ == "__main__":
    app.run(debug=True)