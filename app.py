import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_mail import Mail, Message
import sqlite3

app = Flask(__name__)
app.secret_key = "chassis_secret_2024"

# ── Configuration email ──────────────────
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'info@azmakara.com'
app.config['MAIL_PASSWORD'] = 'kwayescmmhseulfy'
app.config['MAIL_DEFAULT_SENDER'] = 'info@azmakara.com'

mail = Mail(app)

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    db = get_db()
    projects = db.execute("SELECT * FROM projects ORDER BY year DESC LIMIT 6").fetchall()
    db.close()
    return render_template('index.html', projects=projects)

@app.route('/realisations')
def realisations():
    db = get_db()
    category = request.args.get('category', '')
    if category:
        projects = db.execute("SELECT * FROM projects WHERE category=? ORDER BY year DESC", (category,)).fetchall()
    else:
        projects = db.execute("SELECT * FROM projects ORDER BY year DESC").fetchall()
    db.close()
    return render_template('realisations.html', projects=projects, category=category)

@app.route('/projet/<int:id>')
def projet(id):
    db = get_db()
    project = db.execute("SELECT * FROM projects WHERE id=?", (id,)).fetchone()
    db.close()
    if not project:
        return redirect(url_for('realisations'))
    return render_template('projet.html', project=project)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name    = request.form.get('name')
        email   = request.form.get('email')
        phone   = request.form.get('phone', '')
        message = request.form.get('message')
        files   = request.files.getlist('files')

        # Sauvegarde en DB
        db = get_db()
        db.execute("INSERT INTO contacts (name, email, phone, message) VALUES (?, ?, ?, ?)",
                   (name, email, phone, message))
        db.commit()
        db.close()

        # Envoi email
        try:
            msg = Message(
                subject=f"Nouvelle demande de devis — {name}",
                recipients=['info@azmakara.com'],
                body=f"""Nouvelle demande reçue via le site AzMakara :

Nom    : {name}
Email  : {email}
Tél    : {phone if phone else 'Non renseigné'}

Message :
{message}
"""
            )

            # Pièces jointes
            for f in files:
                if f and f.filename:
                    file_data = f.read()
                    if len(file_data) > 0:
                        msg.attach(
                            filename=f.filename,
                            content_type=f.content_type or 'application/octet-stream',
                            data=file_data
                        )

            mail.send(msg)
        except Exception as e:
            print(f"Erreur email : {e}")

        return jsonify({'success': True})
    return render_template('contact.html')

@app.route('/services')
def services():
    return render_template('services.html')

if __name__ == "__main__":
    app.run(debug=True)
