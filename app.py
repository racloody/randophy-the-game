import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'cle-secrete-par-defaut')

@app.route('/')
def home():
    return render_template('index.html', titre="Accueil")

@app.errorhandler(404)
def page_not_found(e):
    return jsonify({"erreur": "Ressource introuvable"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
