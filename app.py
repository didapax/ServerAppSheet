from flask import Flask, request, jsonify, render_template
import sheetsCrud # Importa el módulo con la lógica de AppSheet

app = Flask(__name__)

# --- Rutas de la API Web (Endpoints) ---
# --- NUEVA RUTA: Para servir la página HTML principal ---
@app.route('/')
def index():
    return render_template('index.html')

# 1. LEER - GET /api/productos
@app.route('/api/productos', methods=['GET'])
def get_productos():
    """Endpoint para leer todos los productos."""
    resultado = sheetsCrud.leer_productos()
    if 'error' in resultado:
        return jsonify(resultado), resultado.get('status_code', 500)
    return jsonify({"success": True, "data": resultado.get("Rows", [])})

# 2. INSERTAR - POST /api/productos
@app.route('/api/productos', methods=['POST'])
def add_producto():
    """Endpoint para insertar un nuevo producto."""
    data = request.json
    nombre = data.get('nombre')
    precio = data.get('precio')

    if not nombre or not precio:
        return jsonify({"success": False, "message": "Faltan 'nombre' o 'precio'"}), 400

    resultado = sheetsCrud.insertar_producto(nombre, precio)
    if 'error' in resultado:
        return jsonify(resultado), resultado.get('status_code', 500)
        
    return jsonify({"success": True, "message": "Producto insertado", "data": resultado}), 201

# 3. ACTUALIZAR - PUT /api/productos/<clave_fila>
@app.route('/api/productos/<clave_fila>', methods=['PUT'])
def update_producto(clave_fila):
    """Endpoint para actualizar un producto existente."""
    data = request.json
    nuevo_nombre = data.get('nombre')
    nuevo_precio = data.get('precio')

    if not nuevo_nombre and not nuevo_precio:
        return jsonify({"success": False, "message": "Se requiere 'nombre' o 'precio' para actualizar"}), 400

    resultado = sheetsCrud.actualizar_producto(clave_fila, nuevo_nombre, nuevo_precio)
    if 'error' in resultado:
        return jsonify(resultado), resultado.get('status_code', 500)
        
    return jsonify({"success": True, "message": f"Producto {clave_fila} actualizado", "data": resultado})

# 4. ELIMINAR - DELETE /api/productos/<clave_fila>
@app.route('/api/productos/<clave_fila>', methods=['DELETE'])
def delete_producto(clave_fila):
    """Endpoint para eliminar un producto."""
    resultado = sheetsCrud.eliminar_producto(clave_fila)
    if 'error' in resultado:
        return jsonify(resultado), resultado.get('status_code', 500)
        
    return jsonify({"success": True, "message": f"Producto {clave_fila} eliminado", "data": resultado})

# --- Ejecución del Servidor Web ---
if __name__ == '__main__':
    # Ejecuta el servidor en http://127.0.0.1:5000/
    app.run(debug=True)