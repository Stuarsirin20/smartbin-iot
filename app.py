from flask import Flask, request, redirect, render_template
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

app = Flask(__name__)

# CONEXION MYSQL
def conexion():

    return mysql.connector.connect(
        host="10.127.154.95",
        user="smartbin",
        password="smart123",
        database="smartbin"
    )

# LOGIN
@app.route('/', methods=['GET', 'POST'])

def login():

    mensaje = ""

    if request.method == 'POST':

        usuario = request.form['usuario']
        password = request.form['password']

        if usuario == "admin" and password == "smartbin123":

            return redirect('/dashboard')

        else:

            mensaje = "Usuario incorrecto"

    return f"""

    <html>

    <body style="
    background:#0f172a;
    color:white;
    font-family:Arial;
    text-align:center;
    padding-top:100px;">

        <h1>SmartBin IoT</h1>

        <form method="POST">

            <input type="text"
            name="usuario"
            placeholder="Usuario">

            <br><br>

            <input type="password"
            name="password"
            placeholder="Contraseña">

            <br><br>

            <button type="submit">
                Ingresar
            </button>

        </form>

        <h3>{mensaje}</h3>

    </body>

    </html>

    """

# DASHBOARD
@app.route('/dashboard')

def dashboard():

    db = conexion()

    cursor = db.cursor()

    sql = """
    SELECT *
    FROM niveles_basura
    ORDER BY id DESC
    LIMIT 10
    """

    cursor.execute(sql)

    datos = cursor.fetchall()

    cursor.close()
    db.close()

    datos.reverse()

    niveles = []

    for fila in datos:

        niveles.append(fila[2])

    # GRAFICA
    plt.figure(figsize=(6,4))

    plt.plot(niveles, marker='o')

    plt.title("Historial Nivel Basura")

    plt.xlabel("Lecturas")

    plt.ylabel("Nivel")

    plt.grid(True)

    plt.savefig("static/grafica.png")

    # ULTIMO REGISTRO
    ultimo = datos[-1]

    nivel = ultimo[2]
    estado = ultimo[4]

    if nivel <= 40:

        color = "#22c55e"

    elif nivel <= 70:

        color = "#eab308"

    else:

        color = "#ef4444"

    return render_template(
        "dashboard.html",
        nivel=nivel,
        estado=estado,
        color=color
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)