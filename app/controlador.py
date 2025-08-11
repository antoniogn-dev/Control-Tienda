from app.conexion import Conexion
from app.modelo import *

class Controlador_Clientes:

    def consultar():
        session = Conexion.obtener_sesion()
        clientes = session.query(Cliente).all()
        session.close()
        return [cliente.info() for cliente in clientes]

    def crear(dni, nombre, direccion, celular, email, tipo):
        session = Conexion.obtener_sesion()
        nuevo_cliente = Cliente(dni, nombre, direccion, celular, email, tipo)
        session.add(nuevo_cliente)
        session.commit()

    def actualizar(nombre, direccion, celular, email, tipo, ide):
        session = Conexion.obtener_sesion()
        cliente = session.query(Cliente).filter_by(dni=ide).first()
        if cliente:
            cliente.nombre = nombre
            cliente.direccion = direccion
            cliente.celular = celular
            cliente.email = email
            cliente.tipo = tipo
            session.commit()

    def borrar(ide):
        session = Conexion.obtener_sesion()
        cliente = session.query(Cliente).filter_by(dni=ide).first()
        if cliente:
            session.delete(cliente)
            session.commit()

    def buscar(nombre):
        session = Conexion.obtener_sesion()
        clientes = session.query(Cliente).filter(Cliente.nombre.ilike(f"%{nombre}%")).all()
        session.close()
        return [cliente.info() for cliente in clientes]
    
    def verificar(dni):
        session = Conexion.obtener_sesion()
        clientes = session.query(Cliente).filter(Cliente.dni.ilike(dni)).first()
        session.close()
        #return [cliente.info() for cliente in clientes]
        return clientes


class Controlador_Productos:

    def consultar():
        session = Conexion.obtener_sesion()
        productos = session.query(Producto).all()
        session.close()
        return [producto.info() for producto in productos]
    
    def consultar_saldos():
        session = Conexion.obtener_sesion()
        productos = session.query(Producto).filter(Producto.cant_sal > 0).all()
        session.close()
        return [producto.info() for producto in productos]
    
    def crear(descripcion, talla, categoria, precio, ubicacion, imagen):
        session = Conexion.obtener_sesion()
        nuevo_producto = Producto( descripcion=descripcion, categoria=categoria, talla=talla, precio=precio, ubicacion=ubicacion, imagen=imagen, cant_ing=0.00, cant_ven=0.00)
        session.add(nuevo_producto)
        session.commit()

        codigo_sku = f"PROD_{nuevo_producto.id:05d}"
        nuevo_producto.sku = codigo_sku
        session.commit()

    def modificar(descripcion, talla, categoria, precio, ubicacion, imagen, sku):
        session = Conexion.obtener_sesion()
        producto = session.query(Producto).filter_by(sku=sku).first()
        if producto:
            producto.descripcion = descripcion
            producto.talla = talla
            producto.categoria = categoria
            producto.precio = precio
            producto.ubicacion = ubicacion
            producto.imagen = imagen
            session.commit()

    def actualizar_ingreso(cantidad, sku):
        session = Conexion.obtener_sesion()
        producto = session.query(Producto).filter_by(sku=sku).first()
        if producto:
            producto.cant_ing += float(cantidad)
            session.commit()

    def actualizar_venta(cantidad, sku):
        session = Conexion.obtener_sesion()
        producto = session.query(Producto).filter_by(sku=sku).first()
        if producto:
            producto.cant_ven += float(cantidad)
            session.commit()

    def eliminar_ingreso(cantidad, sku):
        session = Conexion.obtener_sesion()
        producto = session.query(Producto).filter_by(sku=sku).first()
        if producto:
            producto.cant_ing -= float(cantidad)
            session.commit()

    def borrar(cod_sku):
        session = Conexion.obtener_sesion()
        producto = session.query(Producto).filter_by(sku=cod_sku).first()
        if producto:
            session.delete(producto)
            session.commit()
        
    def buscar(descripcion):
        session = Conexion.obtener_sesion()
        productos = session.query(Producto).filter(Producto.descripcion.ilike(f"%{descripcion}%")).all()
        session.close()
        return [producto.info() for producto in productos]
    
    def buscar_producto(cod_sku):
        session = Conexion.obtener_sesion()
        producto = session.query(Producto.sku, Producto.descripcion, Producto.cant_sal, Producto.imagen).filter(sku=cod_sku).first()
        session.close()
        return producto
    
    def buscar_producto_saldo(cod_sku):
        session = Conexion.obtener_sesion()
        productos = session.query(Producto).filter((Producto.sku.ilike(f"%{cod_sku}%")) & (Producto.cant_sal > 0)).all()
        session.close()
        return [producto.info() for producto in productos]


class Controlador_Compras:

    def buscar_id():
        session = Conexion.obtener_sesion()
        compras = session.query(Compras).order_by(Compras.id.desc()).first()
        session.close()
        return compras
    
    def buscar_documento(numero_doc):
        session = Conexion.obtener_sesion()
        documento = session.query(Compras.compra_doc, Compras.dni, Compras.tipo, Compras.sub_total, Compras.igv, Compras.total).filter_by(compra_doc=numero_doc).first()
        session.close()
        return documento
    
    def crear(compra_doc, fecha, tipo, tipo_doc, numero, dni, total, mes, ano, estado):
        session = Conexion.obtener_sesion()
        nuevo_compra_doc = Compras(compra_doc, fecha, tipo, tipo_doc, numero, dni, total, mes, ano, estado)
        session.add(nuevo_compra_doc)
        session.commit()

    def consultar_documentos():
        session = Conexion.obtener_sesion()
        compras = session.query(Compras.fecha, Compras.compra_doc, Compras.tipo_doc, Compras.numero, Cliente.nombre, Compras.total).join(Cliente).all()
        session.close()
        return compras
    
    def borrar_documento(numero_doc):
        session = Conexion.obtener_sesion()
        documento = session.query(Compras).filter_by(compra_doc=numero_doc).first()
        if documento:
            session.delete(documento)
            session.commit()


class Controlador_Ventas:

    def crear(venta_doc, fecha, tipo_doc, numero, dni, total, mes, ano, estado):
        session = Conexion.obtener_sesion()
        nueva_venta_doc = Ventas(venta_doc, fecha, tipo_doc, numero, dni, total, mes, ano, estado)
        session.add(nueva_venta_doc)
        session.commit()

    def buscar_id():
        session = Conexion.obtener_sesion()
        ventas = session.query(Ventas).order_by(Ventas.id.desc()).first()
        session.close()
        return ventas
    
    def buscar_documento(numero_doc):
        session = Conexion.obtener_sesion()
        documento = session.query(Ventas.venta_doc, Ventas.dni, Ventas.sub_total, Ventas.igv, Ventas.total).filter_by(venta_doc=numero_doc).first()
        session.close()
        return documento
    
    def consultar_documentos():
        session = Conexion.obtener_sesion()
        ventas = session.query(Ventas.fecha, Ventas.venta_doc, Ventas.tipo_doc, Ventas.numero, Cliente.nombre, Ventas.total).join(Cliente).all()
        session.close()
        return ventas
    
    




class Controlador_Movimientos:

    def crear(numero_doc, tipo, tipo_doc, numero, sku, dni, cantidad, precio, total, desc_gasto, mes, ano):
        session = Conexion.obtener_sesion()
        nuevo_movimiento = Movimiento(numero_doc, tipo, tipo_doc, numero, sku, dni, cantidad, precio, total, desc_gasto, mes, ano)
        session.add(nuevo_movimiento)
        session.commit()

    def buscar_documento(numero_doc_buscado):
        session = Conexion.obtener_sesion()
        documento = session.query(Movimiento.id, Movimiento.numero_doc, Movimiento.sku , Producto.descripcion, Producto.talla, Movimiento.cantidad, Movimiento.precio, Movimiento.total, Producto.imagen, Movimiento.desc_gasto).join(Movimiento).filter_by(numero_doc=numero_doc_buscado).all()
        session.close()
        return documento
    
    def buscar_gasto(numero_doc):
        session = Conexion.obtener_sesion()
        documento = session.query(Movimiento.id, Movimiento.numero_doc, Movimiento.desc_gasto, Movimiento.cantidad, Movimiento.precio, Movimiento.total).filter_by(numero_doc=numero_doc).all()
        session.close()
        return documento
    
    def borrar_movimiento(numero_id):
        session = Conexion.obtener_sesion()
        movimiento = session.query(Movimiento).filter_by(id=numero_id).first()
        if movimiento:
            session.delete(movimiento)
            session.commit()



class Controlador_Tallas:

    def consultar():
        session = Conexion.obtener_sesion()
        tallas = session.query(Talla).all()
        session.close()
        return [talla.info() for talla in tallas]

    def crear(talla):
        session = Conexion.obtener_sesion()
        nueva_talla = Talla(talla)
        session.add(nueva_talla)
        session.commit()

    def borrar(ctalla):
        session = Conexion.obtener_sesion()
        talla = session.query(Talla).filter_by(talla=ctalla).first()
        if talla:
            session.delete(talla)
            session.commit()
    
    def buscar(talla):
        session = Conexion.obtener_sesion()
        tallas = session.query(Talla).filter(Talla.talla.ilike(f"%{talla}%")).all()
        session.close()
        return [talla.info() for talla in tallas]
    
    def verificar(talla):
        session = Conexion.obtener_sesion()
        tallas = session.query(Talla).filter(Talla.talla.ilike(talla)).all()
        session.close()
        return [talla.info() for talla in tallas]


class Controlador_Tipos:

    def consultar():
        session = Conexion.obtener_sesion()
        tipos = session.query(Tipo).all()
        session.close()
        return [tipo.info() for tipo in tipos]

    def crear(tipo):
        session = Conexion.obtener_sesion()
        nuevo_tipo = Tipo(tipo)
        session.add(nuevo_tipo)
        session.commit()

    def borrar(ctipo):
        session = Conexion.obtener_sesion()
        tipo = session.query(Tipo).filter_by(tipo=ctipo).first()
        if tipo:
            session.delete(tipo)
            session.commit()
    
    def buscar(tipo):
        session = Conexion.obtener_sesion()
        tipos = session.query(Tipo).filter(Tipo.tipo.ilike(f"%{tipo}%")).all()
        session.close()
        return [tipo.info() for tipo in tipos]
    
    def verificar(tipo):
        session = Conexion.obtener_sesion()
        tipos = session.query(Tipo).filter(Tipo.tipo.ilike(tipo)).all()
        session.close()
        return [tipo.info() for tipo in tipos]


class Controlador_Categoria:

    def consultar():
        session = Conexion.obtener_sesion()
        categorias = session.query(Categoria).all()
        session.close()
        return [categoria.info() for categoria in categorias]

    def crear(categoria):
        session = Conexion.obtener_sesion()
        nueva_categoria = Categoria(categoria)
        session.add(nueva_categoria)
        session.commit()

    def borrar(cCategoria):
        session = Conexion.obtener_sesion()
        categoria = session.query(Categoria).filter_by(categoria=cCategoria).first()
        if categoria:
            session.delete(categoria)
            session.commit()

    def buscar(categoria):
        session = Conexion.obtener_sesion()
        categorias = session.query(Categoria).filter(Categoria.categoria.ilike(f"%{categoria}%")).all()
        session.close()
        return [categoria.info() for categoria in categorias]
    
    def verificar(categoria):
        session = Conexion.obtener_sesion()
        categorias = session.query(Categoria).filter(Categoria.categoria.ilike(categoria)).all()
        session.close()
        return [categoria.info() for categoria in categorias]


class Controlador_Ubicacion:

    def consultar():
        session = Conexion.obtener_sesion()
        ubicaciones = session.query(Ubicacion).all()
        session.close()
        return [ubicacion.info() for ubicacion in ubicaciones]

    def crear(ubicacion):
        session = Conexion.obtener_sesion()
        nueva_ubicacion = Ubicacion(ubicacion)
        session.add(nueva_ubicacion)
        session.commit()

    def borrar(cUbicacion):
        session = Conexion.obtener_sesion()
        ubicacion = session.query(Ubicacion).filter_by(ubicacion=cUbicacion).first()
        if ubicacion:
            session.delete(ubicacion)
            session.commit()

    def buscar(ubicacion):
        session = Conexion.obtener_sesion()
        ubicaciones = session.query(Ubicacion).filter(Ubicacion.ubicacion.ilike(f"%{ubicacion}%")).all()
        session.close()
        return [ubicacion.info() for ubicacion in ubicaciones]

    def verificar(ubicacion):
        session = Conexion.obtener_sesion()
        ubicaciones = session.query(Ubicacion).filter(Ubicacion.ubicacion.ilike(ubicacion)).all()
        session.close()
        return [ubicacion.info() for ubicacion in ubicaciones]