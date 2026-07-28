from flask import Flask, jsonify

app = Flask(__name__)

NOMBRE = "Mario Ernesto Lopez Pivaral"
CANCION_FAVORITA = "Espresso - Sabrina Carpenter"

@app.route("/")
def home():
    return jsonify({
        "nombre": NOMBRE,
        "cancion_favorita": CANCION_FAVORITA
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)