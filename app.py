import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'cle-secrete-par-defaut')

@app.route('/')
def home():
    return render_template('index.html', titre="Accueil")

@app.route('/api/items', methods=['GET', 'POST'])
def handle_items():
    if request.method == 'POST':
        data = request.get_json()
        if not data or 'nom' not in data:
            return jsonify({"erreur": "Le champ 'nom' est requis"}), 400
        return jsonify({"message": "Item ajouté", "item": data}), 201
    
    items_exemple = [{"id": 1, "nom": "Objet A"}, {"id": 2, "nom": "Objet B"}]
    return jsonify(items_exemple), 200

@app.errorhandler(404)
def page_not_found(e):
    return jsonify({"erreur": "Ressource introuvable"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
