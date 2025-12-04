from flask import Flask, request, jsonify
from flask_cors import CORS
from database import db

app = Flask(__name__)
CORS(app)

# ---------------------------------
# CONFIGURACIÓN DE LA BASE DE DATOS
# ---------------------------------
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''   # Ajusta si tu MySQL tiene contraseña
app.config['MYSQL_DB'] = 'mimositos'
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

# Inicializar MySQL
db.init_app(app)


# ---------------------------
#  RUTA: Crear cuenta usuario
# ---------------------------
@app.route("/register", methods=["POST"])
def register():
    data = request.json
    nombre = data.get("nombre")
    correo = data.get("correo")
    password = data.get("password")

    conn = db.connection
    cursor = conn.cursor()

    # Validar correo duplicado
    cursor.execute("SELECT * FROM usuarios WHERE correo = %s", (correo,))
    if cursor.fetchone():
        cursor.close()
        return jsonify({"status": "error", "message": "El correo ya está registrado"}), 400

    # Insertar usuario nuevo
    cursor.execute(
        "INSERT INTO usuarios (nombre, correo, password) VALUES (%s, %s, %s)",
        (nombre, correo, password)
    )
    conn.commit()

    cursor.close()
    return jsonify({"status": "ok", "message": "Cuenta creada correctamente"})


# ---------------------------
#  RUTA: Login usuario normal
# ---------------------------
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    correo = data.get("correo")
    password = data.get("password")

    conn = db.connection
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE correo = %s AND password = %s",
        (correo, password)
    )
    user = cursor.fetchone()

    cursor.close()

    if user:
        return jsonify({"status": "ok", "message": "Login correcto", "user": user})
    else:
        return jsonify({"status": "error", "message": "Credenciales incorrectas"}), 401


# ---------------------------
#  RUTA: Login administrador
# ---------------------------
@app.route("/admin/login", methods=["POST"])
def login_admin():
    data = request.json
    correo = data.get("correo")
    admin_id = data.get("admin_id")
    password = data.get("password")

    conn = db.connection
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM admin WHERE correo = %s AND admin_id = %s AND password = %s",
        (correo, admin_id, password)
    )
    admin = cursor.fetchone()

    cursor.close()

    if admin:
        return jsonify({"status": "ok", "message": "Administrador autenticado", "admin": admin})
    else:
        return jsonify({"status": "error", "message": "Credenciales incorrectas"}), 401


# ---------------------------
#  RUTA: Guardar adopción
# ---------------------------
@app.route("/adopcion", methods=["POST"])
def guardar_adopcion():
    data = request.json
    
    nombre = data.get("nombre")
    edad = data.get("edad")
    direccion = data.get("direccion")
    telefono = data.get("telefono")
    mimosito = data.get("mimosito")

    conn = db.connection
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO adopciones (nombre, edad, direccion, telefono, mimosito) VALUES (%s, %s, %s, %s, %s)",
        (nombre, edad, direccion, telefono, mimosito)
    )

    conn.commit()
    cursor.close()

    return jsonify({"status": "ok", "message": "Formulario guardado correctamente"})


# --------------------
#   MAIN
# --------------------
if __name__ == "__main__":
    print("Servidor Flask corriendo en http://127.0.0.1:5000")
    app.run(debug=True)
