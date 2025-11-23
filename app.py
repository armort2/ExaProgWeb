from flask import Flask, render_template, request

app = Flask(__name__)

# Constante de valor por tarro
VALOR_TARRO = 9000

# Filtro para formatear números (unidades de mil con puntos)
@app.template_filter('formato_clp')
def formato_clp(value):
    try:
        value = int(round(value))
        return f"{value:,}".replace(",", ".")
    except:
        return value


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad_str = request.form.get("edad", "").strip()
        cantidad_str = request.form.get("cantidad", "").strip()

        # Validaciones básicas
        if not nombre or not edad_str or not cantidad_str:
            error = "Por favor completa todos los campos."
        else:
            try:
                edad = int(edad_str)
                cantidad = int(cantidad_str)

                if edad <= 0 or cantidad <= 0:
                    error = "La edad y la cantidad deben ser números positivos."
                else:
                    total_sin_descuento = cantidad * VALOR_TARRO

                    # Cálculo de descuento según la pauta:
                    #  - >=18 y <=30: 15%
                    #  - >30: 25%
                    #  - <18: sin descuento
                    descuento_porcentaje = 0

                    if 18 <= edad <= 30:
                        descuento_porcentaje = 15
                    elif edad > 30:
                        descuento_porcentaje = 25

                    monto_descuento = total_sin_descuento * (descuento_porcentaje / 100)
                    total_con_descuento = total_sin_descuento - monto_descuento

                    resultado = {
                        "nombre": nombre,
                        "edad": edad,
                        "cantidad": cantidad,
                        "total_sin_descuento": total_sin_descuento,
                        "descuento_porcentaje": descuento_porcentaje,
                        "monto_descuento": monto_descuento,
                        "total_con_descuento": total_con_descuento,
                    }

            except ValueError:
                error = "La edad y la cantidad deben ser números enteros."

    return render_template("ejercicio1.html", resultado=resultado, error=error)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    error = None

    # Usuarios según enunciado
    usuarios = {
        "juan": {
            "password": "admin",
            "tipo": "administrador",
        },
        "pepe": {
            "password": "user",
            "tipo": "usuario",
        },
    }

    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip().lower()
        password = request.form.get("password", "").strip()

        if usuario in usuarios and password == usuarios[usuario]["password"]:
            tipo = usuarios[usuario]["tipo"]
            # Mensajes EXACTOS según pauta:
            # “Bienvenido administrador juan”
            # “Bienvenido usuario pepe”
            mensaje = f"Bienvenido {tipo} {usuario}"
        else:
            error = "Usuario o contraseña incorrectos"

    return render_template("ejercicio2.html", mensaje=mensaje, error=error)


if __name__ == "__main__":
    app.run(debug=True)
