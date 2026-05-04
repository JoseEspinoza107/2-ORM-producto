from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///productos.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# MODELO PRODUCT

class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"Product('{self.name}', {self.price}, stock={self.stock})"


# CREAR BASE DE DATOS

def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada")


# CREATE (Insertar)

def insert_products():
    with app.app_context():
        p1 = Product(name="Laptop", price=3500.50, stock=10)
        p2 = Product(name="Mouse", price=50.99, stock=25)
        p3 = Product(name="teclado",price=100, stock=35)

        db.session.add(p1)
        db.session.add(p2)
        db.session.add(p3)
        db.session.commit()

        print("Productos insertados")


# READ (Consultar)

def query_products():
    with app.app_context():
        # Todos
        productos = Product.query.all()
        print("Todos:", productos)

        # Filtro
        caros = Product.query.filter(Product.price > 100).all()
        print("Caros:", caros)

        # Uno solo
        print("\nobtener un solo registro")
        producto = Product.query.filter_by(id=1).first()
        print("Producto id 1:", producto)


# UPDATE (Actualizar)

def update_product():
    with app.app_context():
        producto = Product.query.filter_by(id=1).first()

        if producto:
            producto.name = "Laptop Gamer"
            producto.price = 5000
            producto.stock = 5

            db.session.commit()
            print("Producto actualizado")


# DELETE (Eliminar)

def delete_product():
    with app.app_context():
        print("\n Eliminacion de registros")
        producto = Product.query.filter_by(id=3).first()

        if producto:
            db.session.delete(producto)
            db.session.commit()
            print("Producto eliminado satisfactoriamente")
        else:
            print("producto no encontardo")



# EJECUCIÓN COMPLETA

if __name__ == "__main__":
    init_db()
    insert_products()
    query_products()
    update_product()
    delete_product()