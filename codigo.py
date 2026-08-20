from flask import Flask
import random

datos = ["La mayoría de las personas que sufren adicción tecnológica experimentan un fuerte estrés cuando se encuentran fuera del área de cobertura de la red o no pueden utilizar sus dispositivos","Según un estudio realizado en 2018, más del 50% de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones."]
Moneda = ["Cara", "Cruz"]
app = Flask(__name__)

@app.route("/")
def hello_world():
    return '<h1>Hello, World!<a href="/random_date">¡Ver un dato aleatorio!</a></h1>'

@app.route("/random_date")
def dato_random():
    return f'<p>{random.choice(datos)}<a href="/">Volver</a></p>'
@app.route("/moneda")
def moneda():
    return '<p>¡Lanzando una moneda!<a href="/lanzar_moneda">Lanzar</a></p>'
@app.route("/lanzar_moneda")
def lanzar_moneda():
    return f'<p>¡Ha salido {random.choice(Moneda)}!<a href="/">Volver</a></p>'
app.run(debug=True)
