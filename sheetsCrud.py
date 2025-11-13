import requests
import json

# --- Configuración (REEMPLAZA ESTOS VALORES) ---
APP_ID = "tu-app-id-aqui"
TABLE_NAME = "Productos"
ACCESS_KEY = "tu-application-access-key-aqui"
API_ENDPOINT = f"https://api.appsheet.com/api/v2/apps/{APP_ID}/tables/{TABLE_NAME}/Action"

HEADERS = {
    "Content-Type": "application/json",
    "ApplicationAccessKey": ACCESS_KEY
}

def _make_appsheet_request(action, rows_data):
    """Función auxiliar para realizar la petición POST a la API de AppSheet."""
    data = {
        "Action": action,
        "Properties": {
            "Locale": "es-ES",
            "Timezone": "America/Caracas"
        },
        "Rows": rows_data
    }
    
    try:
        response = requests.post(API_ENDPOINT, headers=HEADERS, data=json.dumps(data))
        response.raise_for_status()  # Lanza un error para códigos de estado HTTP 4xx/5xx
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error en la petición AppSheet ({action}): {e}")
        return {"error": str(e), "status_code": response.status_code if 'response' in locals() else 500}

# --- OPERACIONES CRUD ---

# 1. LEER (Find)
def leer_productos():
    """Lee todos los registros."""
    return _make_appsheet_request("Find", [])

# 2. INSERTAR (Add)
def insertar_producto(nombre, precio):
    """Inserta un nuevo producto."""
    row = {
        "Nombre_Producto": nombre,  # ¡Debe coincidir con tu nombre de columna!
        "Precio": precio
    }
    return _make_appsheet_request("Add", [row])

# 3. ACTUALIZAR (Edit)
def actualizar_producto(clave_fila, nuevo_nombre=None, nuevo_precio=None):
    """Actualiza un producto existente."""
    row = {"_RowNumber": clave_fila}  # Usa la columna Key si no es _RowNumber
    if nuevo_nombre is not None:
        row["Nombre_Producto"] = nuevo_nombre
    if nuevo_precio is not None:
        row["Precio"] = nuevo_precio
        
    return _make_appsheet_request("Edit", [row])

# 4. ELIMINAR (Delete)
def eliminar_producto(clave_fila):
    """Elimina un producto."""
    row = {"_RowNumber": clave_fila} # Usa la columna Key si no es _RowNumber
    return _make_appsheet_request("Delete", [row])