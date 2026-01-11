from flask import Flask, request, render_template, session
import secrets

app = Flask(__name__)
app.secret_key = "dev-secret"  # En production = variable d'environnement

# Génération d'un token CSRF et stockage en session
def generate_csrf_token():
    token = secrets.token_hex(16)  # token aléatoire
    session["csrf_token"] = token
    return token

@app.route("/")
def index():
    token = generate_csrf_token()  # On génère un token
    return render_template("form.html", csrf_token=token)

@app.route("/submit", methods=["POST"])
def submit():
    form_token = request.form.get("csrf_token")
    session_token = session.get("csrf_token")

    # Vérification
    if not form_token or form_token != session_token:
        return "Échec CSRF - requête invalide"

    message = request.form.get("message")
    return f"Requête acceptée. Message reçu : {message}"

if __name__ == "__main__":
    app.run(debug=True)