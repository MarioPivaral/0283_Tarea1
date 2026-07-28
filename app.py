from flask import Flask, jsonify

app = Flask(__name__)

NOMBRE = "Mario Ernesto Lopez Pivaral"
ALBUM_FAVORITO = "Short n' Sweet"

@app.route("/")
def home():
    return jsonify({
        "nombre": NOMBRE,
        "album_favorito": ALBUM_FAVORITO
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)