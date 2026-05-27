from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.clientes.models import Cliente

bp_clientes = Blueprint('bp_clientes', __name__, template_folder='templates')

@bp_clientes.route('/')
def index():
    clientes = Cliente.query.all()
    return render_template('clientes/index.html', clientes=clientes)

@bp_clientes.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        c = Cliente(
            nombre=request.form['nombre'],
            telefono=request.form['telefono']
        )
        db.session.add(c)
        db.session.commit()
        return redirect(url_for('bp_clientes.index'))
    return render_template('clientes/create.html')

@bp_clientes.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    c = Cliente.query.get_or_404(id)
    if request.method == 'POST':
        c.nombre   = request.form['nombre']
        c.telefono = request.form['telefono']
        db.session.commit()
        return redirect(url_for('bp_clientes.index'))
    return render_template('clientes/edit.html', cliente=c)

@bp_clientes.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    c = Cliente.query.get_or_404(id)
    db.session.delete(c)
    db.session.commit()
    return redirect(url_for('bp_clientes.index'))
