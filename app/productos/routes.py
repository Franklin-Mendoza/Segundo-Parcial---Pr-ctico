from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.productos.models import Producto

bp_productos = Blueprint('bp_productos', __name__, template_folder='templates')

@bp_productos.route('/')
def index():
    productos = Producto.query.all()
    return render_template('productos/index.html', productos=productos)

@bp_productos.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        p = Producto(
            nombre=request.form['nombre'],
            precio=request.form['precio'],
            stock=request.form['stock']
        )
        db.session.add(p)
        db.session.commit()
        return redirect(url_for('bp_productos.index'))
    return render_template('productos/create.html')

@bp_productos.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    p = Producto.query.get_or_404(id)
    if request.method == 'POST':
        p.nombre = request.form['nombre']
        p.precio = request.form['precio']
        p.stock  = request.form['stock']
        db.session.commit()
        return redirect(url_for('bp_productos.index'))
    return render_template('productos/edit.html', producto=p)

@bp_productos.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    p = Producto.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    return redirect(url_for('bp_productos.index'))
