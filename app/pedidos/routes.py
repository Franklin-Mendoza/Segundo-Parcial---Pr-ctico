from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.pedidos.models import Pedido
from app.clientes.models import Cliente
from app.productos.models import Producto

bp_pedidos = Blueprint('bp_pedidos', __name__, template_folder='templates')

@bp_pedidos.route('/')
def index():
    pedidos = Pedido.query.all()
    return render_template('pedidos/index.html', pedidos=pedidos)

@bp_pedidos.route('/create', methods=['GET', 'POST'])
def create():
    clientes  = Cliente.query.all()
    productos = Producto.query.all()
    if request.method == 'POST':
        p = Pedido(
            fecha=request.form['fecha'],
            monto=request.form['monto'],
            cliente_id=request.form['cliente_id'],
            producto_id=request.form['producto_id']
        )
        db.session.add(p)
        db.session.commit()
        return redirect(url_for('bp_pedidos.index'))
    return render_template('pedidos/create.html', clientes=clientes, productos=productos)

@bp_pedidos.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    p         = Pedido.query.get_or_404(id)
    clientes  = Cliente.query.all()
    productos = Producto.query.all()
    if request.method == 'POST':
        p.fecha       = request.form['fecha']
        p.monto       = request.form['monto']
        p.cliente_id  = request.form['cliente_id']
        p.producto_id = request.form['producto_id']
        db.session.commit()
        return redirect(url_for('bp_pedidos.index'))
    return render_template('pedidos/edit.html', pedido=p, clientes=clientes, productos=productos)

@bp_pedidos.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    p = Pedido.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    return redirect(url_for('bp_pedidos.index'))
