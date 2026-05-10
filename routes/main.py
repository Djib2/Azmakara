from flask import Blueprint, render_template, request, redirect, url_for, jsonify
import sqlite3

main_bp = Blueprint('main', __name__)

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@main_bp.route('/')
def index():
    db = get_db()
    projects = db.execute("SELECT * FROM projects ORDER BY year DESC LIMIT 6").fetchall()
    db.close()
    return render_template('index.html', projects=projects)

@main_bp.route('/realisations')
def realisations():
    db = get_db()
    category = request.args.get('category', '')
    if category:
        projects = db.execute("SELECT * FROM projects WHERE category=? ORDER BY year DESC", (category,)).fetchall()
    else:
        projects = db.execute("SELECT * FROM projects ORDER BY year DESC").fetchall()
    db.close()
    return render_template('realisations.html', projects=projects, category=category)

@main_bp.route('/projet/<int:id>')
def projet(id):
    db = get_db()
    project = db.execute("SELECT * FROM projects WHERE id=?", (id,)).fetchone()
    db.close()
    if not project:
        return redirect(url_for('realisations'))
    return render_template('projet.html', project=project)

@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        message = request.form.get('message')
        db = get_db()
        db.execute("INSERT INTO contacts (name, email, phone, message) VALUES (?, ?, ?, ?)",
                   (name, email, phone, message))
        db.commit()
        db.close()
        return jsonify({'success': True, 'message': 'Message envoyé avec succès!'})
    return render_template('contact.html')

@main_bp.route('/services')
def services():
    return render_template('services.html')
