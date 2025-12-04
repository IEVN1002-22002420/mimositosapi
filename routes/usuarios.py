from flask import Blueprint, request, jsonify
from models.db import ejecutar_consulta

usuarios_bp = Blueprint("usuarios", __name__)

@usuarios_bp.route("/registrar", methods=["POST"])
def registrar_usuario():
    data = request.get_json()
    query = """INSERT INTO usuarios(nombre, correo, password) VALUES(%s, %s, %s)"""
    ejecutar_consulta(query, (data["nombre"], data["correo"], data["password"]))
    return jsonify({"mensaje": "Usuario registrado correctamente"})
