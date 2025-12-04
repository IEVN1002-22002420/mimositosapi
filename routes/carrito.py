from flask import Blueprint, request, jsonify
from models.db import ejecutar_consulta

carrito_bp = Blueprint("carrito", __name__)

@carrito_bp.route("/agregar", methods=["POST"])
def agregar_carrito():
    data = request.get_json()

    query = """
        INSERT INTO carrito(producto_id, color, tamano, precio)
        VALUES(%s, %s, %s, %s)
    """

    ejecutar_consulta(query, (
        data["producto_id"],
        data["color"],
        data["tamano"],
        data["precio"]
    ))

    return jsonify({"mensaje": "Producto agregado al carrito"})
