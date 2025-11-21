from flask import Flask, request
from controllers import usuario_controller, cliente_controller, producto_controller, venta_controller
from database import db


from models.usuario_model import Usuario

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///ventas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
app.register_blueprint(usuario_controller.usuario_bp)
app.register_blueprint(cliente_controller.cliente_bp)
app.register_blueprint(producto_controller.producto_bp)
app.register_blueprint(venta_controller.venta_bp)


@app.context_processor
def inject_activate_path():
    def is_active(path):
        return 'active' if request.path == path else ''
    return(dict(is_active = is_active))

@app.route("/")
def home():
    return """
        <h1>APLICACION DE VENTAS</h1>
        <a href='/usuarios'>
            <button style='padding:10px 20px; font-size:16px;'>Ir a Usuarios</button>
        </a>
    """

if __name__ == "__main__":
    with app.app_context():
        db.create_all() 

    app.run(debug=True)
