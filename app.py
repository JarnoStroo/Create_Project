from flask import Flask

# Maak de Flask-aplicatie aan.
app = Flask(__name__)

# Startpagina: toont een begroeting op "/".
@app.route("/")
def create():
    return "Hallo vanuit Azure"

# Health check: geeft JSON terug zodat machines kunnen zien of de app draait.
@app.route("/health")
def health():
    return {"status": "ok"}

# About pagina.
@app.route("/about")
def about():
    return {"naam": "Create_Project", "versie": "1.0"}

# Start de webserver alleen als je dit bestand direct draait (python app.py).
# host 0.0.0.0 = bereikbaar van buitenaf (nodig voor Docker en de VM), poort 5000.
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

