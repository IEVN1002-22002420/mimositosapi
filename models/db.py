from flask import current_app

def ejecutar_consulta(query, params=None):
    db = current_app.extensions['mysql']
    cursor = db.connection.cursor()
    cursor.execute(query, params or ())
    db.connection.commit()
    return cursor
