from flask import Blueprint, request, redirect, url_for
from datetime import datetime
from models.venta_model import Venta
from models.cliente_model import Cliente
from models.producto_model import Producto
from views import ventas_view

venta_bp = Blueprint('venta', __name__, url_prefix="/ventas")

@venta_bp.route("/")
def index():
    ventas = Venta.get_all()
    return ventas_view.list(ventas)

@venta_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        cliente_id = request.form["cliente_id"]
        producto_id = request.form["producto_id"]
        cantidad = request.form["cantidad"]
        fecha_str = request.form["fecha"]

        fecha = datetime.strptime(fecha_str,'%Y-%m-%d').date()

        venta = Venta(cliente_id=cliente_id, producto_id=producto_id, cantidad=cantidad, fecha=fecha)
        venta.save()
        return redirect(url_for("venta.index"))

    clientes = Cliente.get_all()
    productos = Producto.get_all()
    return ventas_view.create(clientes, productos)

@venta_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    venta = Venta.get_by_id(id)

    if request.method == "POST":
        cliente_id = request.form["cliente_id"]
        producto_id = request.form["producto_id"]
        cantidad = request.form["cantidad"]
        fecha_str = request.form["fecha"]

        fecha = datetime.strptime(fecha_str,'%Y-%m-%d').date()

        venta.update(cliente_id=cliente_id, producto_id=producto_id, cantidad=cantidad, fecha=fecha)
        return redirect(url_for("venta.index"))

    clientes = Cliente.get_all()
    productos = Producto.get_all()
    return ventas_view.edit(venta, clientes, productos)

@venta_bp.route("/delete/<int:id>")
def delete(id):
    venta = Venta.get_by_id(id)
    venta.delete()
    return redirect(url_for("venta.index"))
