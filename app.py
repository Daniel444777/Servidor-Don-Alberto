import os
import datetime
from flask import Flask, jsonify, request

app = Flask(__name__)

# --- RUTA DE PERITAJES ---
@app.route('/api/peritajes', methods=['POST'])
def registrar_peritaje():
    datos = request.get_json()
    
    # Obtenemos la placa y la convertimos a mayúsculas para estandarizar el formato
    placa = datos.get('placa', '').upper() 
    
    # Simulamos el objeto del nuevo peritaje
    nuevo_peritaje = {
        "placa": placa,
        "fecha": str(datetime.date.today()),
        "estado": "Pendiente"
    }
    return jsonify({"mensaje": "Peritaje registrado", "datos": nuevo_peritaje}), 201


# --- MÓDULO DE INVENTARIO ---
@app.route('/api/inventario', methods=['GET', 'POST'])
def registrar_inventario():
    # Eliminamos el error_forzado = 1 / 0 para que la ruta responda correctamente
    return jsonify({"mensaje": "Inventario registrado con éxito"}), 200


# --- CONFIGURACIÓN DE ARRANQUE PARA LA NUBE (RENDER) ---
if __name__ == "__main__":
    # Render asigna dinámicamente un puerto en la variable de entorno PORT
    # Si no existe (entorno local), usa el puerto 5000 por defecto
    port = int(os.environ.get('PORT', 5000))
    
    # host='0.0.0.0' permite que el contenedor escuche peticiones externas
    app.run(host='0.0.0.0', port=port, debug=False)