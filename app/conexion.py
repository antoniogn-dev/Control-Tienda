from util.generic import crear_carpeta_si_no_existe
from app.modelo import *


class Conexion:

    ENGINE = None
    SESSION = None
    RUTA = "./"
    NOMBRE_CARPETA = "database"
    DATABASE_NAME = "Tienda.db"

    def inicializar(database_name):
        crear_carpeta_si_no_existe(Conexion.RUTA, Conexion.NOMBRE_CARPETA)
        Conexion.engine = create_engine(f"sqlite:///{Conexion.RUTA}/{Conexion.NOMBRE_CARPETA}/{Conexion.DATABASE_NAME}")
        Base.metadata.create_all(Conexion.engine)
        Conexion.Session = sessionmaker(bind=Conexion.engine)

    def conexionBBDD():
        Base.metadata.create_all(Conexion.engine)

    def eliminarBBDD(table):
        Base.metadata.tables[f"{table}"].drop(Conexion.engine, checkfirst=True)

    def obtener_sesion():
        Conexion.inicializar("base")
        #print("CONEXION EXITOSA")
        return Conexion.Session()


