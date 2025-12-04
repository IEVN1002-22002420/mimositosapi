from flask import Blueprint, jsonify
from models.db import ejecutar_consulta

catalogo_bp = Blueprint("catalogo", __name__)

@catalogo_bp.route("/productos", methods=["GET"])
def obtener_productos():
    query = "SELECT id, nombre, modelo, precio FROM productos"
    cursor = ejecutar_consulta(query)

    productos = []
    for fila in cursor.fetchall():
        productos.append({
            "id": fila[0],
            "name": fila[1],
            "model": fila[2],
            "price": fila[3]
        })

    return jsonify(productos)
