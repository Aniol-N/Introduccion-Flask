from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/render", methods=["POST"])
def render():
    nombre = request.form["nombre"]
    precio = int(request.form["precio"])
    descripcionPrecio = ""

    if precio > 100:
        descripcionPrecio = "El precio del producto es caro."
    elif precio < 100:
        descripcionPrecio = "El precio del producto es barato."
    else:
        descripcionPrecio = "El precio del producto es justo."
        

    return render_template("render.html", nombre=nombre, precio=precio, descripcionPrecio=descripcionPrecio)


if __name__ == "__main__":
    app.run(debug=True)
