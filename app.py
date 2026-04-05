import csv
import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'signatures.csv')
FIELDNAMES = ['timestamp', 'nom', 'email', 'adresse', 'code_postal', 'ville', 'departement']


def ensure_csv():
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()


def count_signatures():
    ensure_csv()
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return sum(1 for row in csv.DictReader(f))
    except Exception:
        return 0


@app.route('/', methods=['GET'])
def index():
    count = count_signatures()
    return render_template('index.html', count=count)


@app.route('/sign', methods=['POST'])
def sign():
    ensure_csv()
    nom = request.form.get('nom', '').strip()
    email = request.form.get('email', '').strip()
    adresse = request.form.get('adresse', '').strip()
    code_postal = request.form.get('code_postal', '').strip()
    ville = request.form.get('ville', '').strip()
    departement = request.form.get('departement', '').strip()
    consentement = request.form.get('consentement', '')

    if not all([nom, email, ville, consentement]):
        count = count_signatures()
        return render_template('index.html', count=count, error="Veuillez remplir tous les champs obligatoires.")

    with open(DATA_FILE, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow({
            'timestamp': datetime.utcnow().isoformat(),
            'nom': nom,
            'email': email,
            'adresse': adresse,
            'code_postal': code_postal,
            'ville': ville,
            'departement': departement,
        })

    return redirect(url_for('confirmation', nom=nom))


@app.route('/confirmation')
def confirmation():
    nom = request.args.get('nom', '')
    count = count_signatures()
    return render_template('confirmation.html', nom=nom, count=count)


if __name__ == '__main__':
    ensure_csv()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
