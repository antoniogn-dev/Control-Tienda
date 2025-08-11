from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, Numeric, Float, Computed
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from sqlalchemy.sql import func

Base = declarative_base()

class Cliente(Base):
    __tablename__ = "clientes"

    dni = Column(String(11), primary_key=True, unique=True)
    nombre = Column(String(50), nullable=False)
    direccion = Column(String(160), nullable=False)
    celular = Column(String)
    email = Column(String, nullable=False)
    tipo = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    clientes = relationship("Movimiento", back_populates="cliente")
    clientes_compra = relationship("Compras", back_populates="cliente")
    clientes_venta = relationship("Ventas", back_populates="cliente")


    def __init__(self, dni, nombre, direccion, celular, email, tipo):
        self.dni = dni
        self.nombre = nombre
        self.direccion = direccion
        self.celular = celular
        self.email = email
        self.tipo = tipo

    def info(self):
        return f"{self.dni},{self.nombre},{self.direccion},{self.celular},{self.email},{self.tipo}"
    
class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    sku = Column(String(12), unique=True)
    descripcion = Column(String(50), nullable=False)
    categoria = Column(String(8), nullable=False)
    talla = Column(String(5), nullable=False)
    precio = Column(Numeric(10,2))
    ubicacion = Column(String(12), nullable=False)
    imagen = Column(String, nullable=False)
    cant_ing = Column(Float, default=0.00)
    cant_ven = Column(Float, default=0.00)
    cant_sal = Column(Float, Computed("cant_ing - cant_ven"))
    create_at = Column(DateTime(timezone=True), server_default=func.now())

    productos = relationship("Movimiento", back_populates="producto")

    def __init__(self, descripcion, talla, categoria, ubicacion, precio, imagen, cant_ing, cant_ven):
        self.descripcion = descripcion
        self.talla = talla
        self.categoria = categoria
        self.ubicacion = ubicacion
        self.precio = precio
        self.imagen = imagen
        self.cant_ing = cant_ing
        self.cant_ven = cant_ven
        
    def info(self):
        return f"{self.sku}, {self.descripcion}, {self.talla}, {self.categoria}, {self.precio}, {self.ubicacion}, {self.imagen}, {self.cant_ing}, {self.cant_ven}, {self.cant_sal}, {self.create_at}"
    


class Movimiento(Base):
    __tablename__ = "movimientos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    numero_doc = Column(String(15), nullable=False)
    tipo = Column(String(6), nullable=False)
    tipo_doc = Column(String(7), nullable=False)
    numero = Column(String(15), nullable=False)
    cantidad = Column(Integer, default=0)
    precio = Column(Numeric(10,2), default=0)
    total = Column(Numeric(10,2), default=0)
    igv = Column(Numeric(10,2), Computed("total - sub_total"))
    sub_total = Column(Numeric(10,2), Computed("total / 1.18"))
    desc_gasto = Column(String(20))
    mes = Column(String(10))
    ano = Column(String(4))
    dni = Column(String(11), ForeignKey("clientes.dni"))
    sku = Column(String(6), ForeignKey("productos.sku"))

    cliente = relationship("Cliente", back_populates="clientes")
    producto = relationship("Producto", back_populates="productos")


    def __init__(self, numero_doc, tipo, tipo_doc, numero, sku, dni, cantidad, precio, total, desc_gasto, mes, ano):
        self.numero_doc = numero_doc
        self.tipo = tipo
        self.tipo_doc = tipo_doc
        self.numero = numero
        self.sku = sku
        self.cantidad = cantidad
        self.precio = precio
        self.dni = dni
        self.total = total
        self.desc_gasto = desc_gasto
        self.mes = mes
        self.ano = ano
        
   

class Compras(Base):
    __tablename__ = "compras"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    compra_doc = Column(String(15), unique=True)
    fecha = Column(String(10), nullable=False)
    tipo = Column(String(15), nullable=False)
    tipo_doc = Column(String(10), nullable=False)
    numero = Column(String(15), nullable=False)
    dni = Column(String(11), ForeignKey("clientes.dni"))
    total = Column(Numeric(10,2), default=0)
    sub_total = Column(Numeric(10,2), Computed("total / 1.18"))
    igv = Column(Numeric(10,2), Computed("total - sub_total"))
    mes = Column(String(10))
    ano = Column(String(4))
    estado = Column(String(10), nullable=False)

    cliente = relationship("Cliente", back_populates="clientes_compra")

    def __init__(self, compra_doc, fecha, tipo, tipo_doc, numero, dni, total, mes, ano, estado):
        self.compra_doc = compra_doc
        self.fecha = fecha
        self.tipo = tipo
        self.tipo_doc = tipo_doc
        self.numero = numero
        self.dni = dni
        self.total = total
        self.mes = mes
        self.ano = ano
        self.estado = estado

    def info(self):
        return f"{self.id}, {self.compra_doc}, {self.fecha}, {self.tipo}, {self.tipo_doc}, {self.numero}, {self.dni}, {self.sub_total}, {self.igv}, {self.total}, {self.mes}, {self.ano}, {self.estado}"


class Ventas(Base):
    __tablename__ = "ventas"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    venta_doc = Column(String(15), unique=True)
    fecha = Column(String(10), nullable=False)
    tipo_doc = Column(String(10), nullable=False)
    numero = Column(String(15), nullable=False)
    dni = Column(String(11), ForeignKey("clientes.dni"))
    total = Column(Numeric(10,2), default=0)
    sub_total = Column(Numeric(10,2), Computed("total / 1.18"))
    igv = Column(Numeric(10,2), Computed("total - sub_total"))
    mes = Column(String(10))
    ano = Column(String(4))
    estado = Column(String(10), nullable=False)

    def __init__(self, venta_doc, fecha, tipo_doc, numero, dni, total, mes, ano, estado):
        self.venta_doc = venta_doc
        self.fecha = fecha
        self.tipo_doc = tipo_doc
        self.numero = numero
        self.dni = dni
        self.total = total
        self.mes = mes
        self.ano = ano
        self.estado = estado

    cliente = relationship("Cliente", back_populates="clientes_venta")


class Talla(Base):
    __tablename__ = "tallas"

    talla = Column(String(5), primary_key=True)

    def __init__(self, talla):
        self.talla = talla

    def info(self):
        return self.talla
    

class Ubicacion(Base):
    __tablename__ = "ubicaciones"

    ubicacion = Column(String(20), primary_key=True)

    def __init__(self, ubicacion):
        self.ubicacion = ubicacion

    def info(self):
        return self.ubicacion
    

class Tipo(Base):
    __tablename__ = "tipos"

    tipo = Column(String(20), primary_key=True)

    def __init__(self, tipo):
        self.tipo = tipo

    def info(self):
        return f"{self.tipo}"


class Categoria(Base):
    __tablename__ = "categorias"

    categoria = Column(String(20), primary_key=True)

    def __init__(self, categoria):
        self.categoria = categoria

    def info(self):
        return f"{self.categoria}"