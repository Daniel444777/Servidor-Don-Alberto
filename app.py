from flask import Flask, jsonify, request
import json
import datetime

app = Flask(__name__)

# --- RUTA DE PERITAJES (Versión vieja sin corregir para chocar con main) ---
@app.route('/api/peritajes', methods=['POST'])
def registrar_peritaje():
    datos = request.get_json()
    
    # Bug: Guarda la placa directamente sin .upper()
    placa = datos.get('placa','') 
    
    nuevo_peritaje = {
        "placa": placa,
        "fecha": str(datetime.date.today()),
        "estado": "Pendiente"
    }
    return jsonify({"mensaje": "Peritaje registrado", "datos": nuevo_peritaje}), 201


# --- EL NUEVO MÓDULO DE INVENTARIO ---
@app.route('/api/inventario', methods=['POST'])
def registrar_inventario():
    return "Inventario registrado"


if __name__ == "__main__":
    app.run(debug=True)