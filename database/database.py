import sqlite3
from resources.errores import Errores
import json
from datetime import datetime


def crear_tablas():
    tabla_usuario ="""
    CREATE TABLE IF NOT EXISTS usuario (
        id_legajo TEXT PRIMARY KEY,                   
        nombre_usuario TEXT NOT NULL,  
        password VARCHAR(255) NOT NULL,         
        dni INT NOT NULL,                        
        rol TEXT NOT NULL,                    
        sector TEXT NOT NULL,                
        estado TEXT NOT NULL,                 
        fecha_ingreso TIMESTAMP DEFAULT CURRENT_TIMESTAMP,                 
        fecha_egreso DATE                            
    );
    """

    tabla_ticket ="""
    CREATE TABLE IF NOT EXISTS ticket (
        id_ticket INTEGER PRIMARY KEY AUTOINCREMENT,    
        id_legajo INT NOT NULL,                           
        sector VARCHAR(100) NOT NULL,                
        problema VARCHAR(255) NOT NULL,              
        descripcion TEXT,                            
        fecha_ticket TIMESTAMP DEFAULT CURRENT_TIMESTAMP,     

        FOREIGN KEY (id_legajo) REFERENCES usuario(id_legajo) 
    );
    """

    tabla_reportes = """
    CREATE TABLE IF NOT EXISTS reportes (
        id_ticket INT,                               
        id_legajo TEXT NOT NULL,                               
        accion TEXT NOT NULL,                            
        fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,  

        PRIMARY KEY (id_ticket, id_legajo),          
        FOREIGN KEY (id_ticket) REFERENCES ticket(id_ticket),  
        FOREIGN KEY (id_legajo) REFERENCES usuario(id_legajo)  
    );
    """

    try:
        with sqlite3.connect("muni.db") as conn:
            cursor = conn.cursor()

            cursor.execute(tabla_usuario)
            cursor.execute(tabla_ticket)
            cursor.execute(tabla_reportes)
            
            conn.commit()
    except Exception as e:
        print(f"error en tabla: {e}")

### LEGAJO ###

def obtener_legajo_json():
    with open('sesion_activa.json', 'r') as json_file:
        legajo = json.load(json_file)
        return legajo['legajo']


### BARRA IZQUIERDA ###

def database_barra_izquierda_rol_nombre(id_legajo):
    consulta = "SELECT nombre_usuario, rol FROM usuario WHERE id_legajo = ?"
    
    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(consulta, (id_legajo,))
        resultado = cursor.fetchone()
        
    return resultado


### DASHBOARD ###

def database_dashboard_usuario_cantidad():
    recojer_usuarios = "SELECT COUNT(id_legajo) FROM usuario"

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(recojer_usuarios)
        total_usuarios = cursor.fetchall()

    return total_usuarios


def database_dashboard_ticket_cantidad():
    recojer_tickets = "SELECT COUNT(id_ticket) FROM ticket"

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(recojer_tickets)
        total_tickets = cursor.fetchall()

    return total_tickets


def database_dashboard_usuarios_estadistica():
    usuarios_estadistica_rol = """SELECT COUNT(CASE WHEN rol = 'User' THEN 1 END),
                                    COUNT(CASE WHEN rol = 'Admin' THEN 1 END)
                                    FROM usuario;
                                    """
    usuarios_estadistica_estado = """SELECT COUNT(CASE WHEN estado = 'Activo' THEN 1 END),
                                    COUNT(CASE WHEN estado = 'Inactivo' THEN 1 END)
                                    FROM usuario;
                                    """


    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(usuarios_estadistica_rol)
        try:
            usuario_rol = cursor.fetchone()
        except:
            usuario_rol = 0
    users_rol = usuario_rol[0]
    admins_rol = usuario_rol[1]

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(usuarios_estadistica_estado)
        try:
            usuario_estado = cursor.fetchone()
        except:
            usuario_estado = 0
    activo_estado = usuario_estado[0]
    inactivo_estado = usuario_estado[1]

    return users_rol, admins_rol, activo_estado, inactivo_estado


def ingresar_dashboard(consulta):
    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(consulta)
        try:
            return cursor.fetchone()[0]
        except:
            return 0


def database_dashboard_ticket_relevar():
    datos = []

    consulta_sin_relevamiento = "SELECT COUNT(id_ticket) FROM ticket WHERE sector = 'Sin relevamiento'"
    consulta_capital_humano = "SELECT COUNT(id_ticket) FROM ticket WHERE sector = 'Capital Humano'"
    consulta_desarrollo = "SELECT COUNT(id_ticket) FROM ticket WHERE sector = 'Desarrollo'"
    consulta_base_datos = "SELECT COUNT(id_ticket) FROM ticket WHERE sector = 'Base de datos'"
    consulta_redes = "SELECT COUNT(id_ticket) FROM ticket WHERE sector = 'Redes'"
    consulta_infraestructura = "SELECT COUNT(id_ticket) FROM ticket WHERE sector = 'Infraestructura'"

    consultas = [consulta_sin_relevamiento, consulta_capital_humano, consulta_desarrollo,
                consulta_base_datos, consulta_redes, consulta_infraestructura]
    
    for consulta in consultas:
        datos.append(ingresar_dashboard(consulta))
    
    return datos


def database_dashboard_ticket_problematica():
    datos = []

    consulta_alta_usuario = "SELECT COUNT(id_ticket) FROM ticket WHERE problema = 'Alta de usuarios'" 
    consulta_baja_usuario = "SELECT COUNT(id_ticket) FROM ticket WHERE problema = 'Baja de usuarios'" 
    consulta_error_impresora = "SELECT COUNT(id_ticket) FROM ticket WHERE problema = 'Error de impresora'"
    consulta_error_conectividad = "SELECT COUNT(id_ticket) FROM ticket WHERE problema = 'Error de conectividad'" 
    consulta_problema_permisos = "SELECT COUNT(id_ticket) FROM ticket WHERE problema = 'Problema de permisos'" 
    consulta_otro = "SELECT COUNT(id_ticket) FROM ticket WHERE problema = 'Otro'" 

    consultas = [consulta_alta_usuario, consulta_baja_usuario, consulta_error_impresora, 
                    consulta_error_conectividad, consulta_problema_permisos, consulta_otro]
    
    for consulta in consultas:
        datos.append(ingresar_dashboard(consulta))
    
    return datos


### REPORTES ###

def filtrar_reportes_sql(crear_ticket, crear_usuario, activo_usuario, desactivo_usuario):
    if not (crear_ticket or crear_usuario or activo_usuario or desactivo_usuario):
        return []  # Retorna una lista vacía si no hay filtros seleccionados

    
    query = """SELECT id_legajo, id_ticket, fecha, accion 
    FROM reportes WHERE 1=1"""
    params = []
    conditions = []

    if crear_ticket:
        conditions.append("accion LIKE ?")
        params.append(f"%ha creado el ticket%")
    if crear_usuario:
        conditions.append("accion LIKE ?")
        params.append(f"%ha creado el usuario%")
    if activo_usuario:
        conditions.append("accion LIKE ?")
        params.append(f"%ha activado el usuario%")
    if desactivo_usuario:
        conditions.append("accion LIKE ?")
        params.append(f"%ha desactivado el usuario%")

    if conditions:
        query += " AND (" + " OR ".join(conditions) + ")"
    
    query += " ORDER BY fecha DESC"

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        datos = cursor.fetchall()

    return datos

def database_reportes_insertar(id_legajo, accion, id_ticket=None):

    insertar_reporte = "INSERT INTO reportes (id_legajo, id_ticket, accion) VALUES (?, ?, ?)"

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(insertar_reporte, (id_legajo, id_ticket, accion))
        conn.commit()

def database_reportes_recoger():

    recojer_reportes = "SELECT id_legajo, id_ticket, fecha, accion FROM reportes ORDER BY fecha DESC"

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(recojer_reportes)
        try:
            result = cursor.fetchall()
        except:
            result = []
    return result

### usuarios ###

def agregar_administrador():
    id_legajo = 'U000000'
    nombre_usuario = 'Korevia'
    password = 'admin'
    dni = 00000000
    rol = 'Admin'
    sector = 'soporte'
    estado = 'Activo'

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        
        cursor.execute("SELECT 1 FROM usuario WHERE id_legajo = ? OR dni = ?", (id_legajo, dni))
        existe = cursor.fetchone()
        
        if existe:
            pass
        else:
            consulta_sql = """
            INSERT INTO usuario (id_legajo, nombre_usuario, password, dni, rol, sector, estado) VALUES (?, ?, ?, ?, ?, ?, 'Activo')
            """
            cursor.execute(consulta_sql, (id_legajo, nombre_usuario, password, dni, rol, sector))
            conn.commit()


def agregar_usuario_sql(id_legajo, nombre_usuario, password, dni, rol, self):

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        
        cursor.execute("SELECT 1 FROM usuario WHERE id_legajo = ? OR dni = ?", (id_legajo, dni))
        existe = cursor.fetchone()
        
        if existe:
            aviso = Errores(self.home)
            aviso.anuncios("Usuario existente")
        else:
            consulta_sql = """
            INSERT INTO usuario (id_legajo, nombre_usuario, password, dni, rol, sector, estado) VALUES (?, ?, ?, ?, ?, 'soporte', 'Activo')
            """
            cursor.execute(consulta_sql, (id_legajo, nombre_usuario, password, dni, rol))
            conn.commit()

            self.home.opcion_actual = None
            self.home.cambiar_submenu("Usuarios")


### Database usuarios ###

def filtrar_usuarios_sql(rol, dni, legajo, nombre):
    query = """SELECT nombre_usuario, dni, rol, id_legajo, 
    strftime('%d-%m-%Y', fecha_ingreso) AS fecha_ingreso, 
    strftime('%d-%m-%Y', fecha_egreso) AS fecha_egreso 
    FROM usuario WHERE 1=1"""
    params = []

    if rol:
        query += " AND rol = ?"
        params.append(rol)
    if dni:
        query += " AND dni LIKE ?"
        params.append(f"%{dni}%")
    if legajo:
        query += " AND id_legajo LIKE ?"
        params.append(f"%{legajo}%")
    if nombre:
        query += " AND nombre_usuario LIKE ?"
        params.append(f"%{nombre}%")

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        datos = cursor.fetchall()

    return datos

def verificar_login_sql(id_legajo, password):

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        
        cursor.execute("SELECT 1 FROM usuario WHERE id_legajo = ? AND password = ? AND estado = 'Activo'", (id_legajo, password))
        existe = cursor.fetchone()
        
        if existe:
            return True
        else:
            return False


def sacar_datos_usuarios_sql():
    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        
        cursor.execute("SELECT nombre_usuario, dni, rol, id_legajo, strftime('%d-%m-%Y', fecha_ingreso) AS fecha_ingreso, strftime('%d-%m-%Y', fecha_egreso) AS fecha_egreso FROM usuario")
        resultados = cursor.fetchall()
        
        return resultados


def obtener_estado_usuarios_sql(id_legajo):
    estado_de_usuario = "SELECT estado FROM usuario WHERE id_legajo=?"
    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(estado_de_usuario, (id_legajo,))
        estado = cursor.fetchone()
    return estado[0]


def desactivar_usuarios_sql(id_legajo):
    fecha_actual = datetime.now().strftime("%Y-%m-%d")  # Obtiene la fecha actual
    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE usuario SET estado = 'Inactivo', fecha_egreso = ? WHERE id_legajo=?", (fecha_actual, id_legajo))
        conn.commit()


def activar_usuarios_sql(id_legajo):
    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE usuario SET estado = 'Activo', fecha_egreso = NULL WHERE id_legajo=?", (id_legajo,))
        conn.commit()


def obtener_fecha_egreso(id_legajo):
    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT fecha_egreso FROM usuario WHERE id_legajo=?", (id_legajo,))
        try:
            fecha_egreso = cursor.fetchone()
        except:
            fecha_egreso = None

    return fecha_egreso[0]


### database ticket ###

def database_recojer_datos_ticket(id_legajo):
    sql_agarrar_numero_tickets = "SELECT COUNT(id_ticket) FROM ticket"
    sql_nombre_usuario = "SELECT nombre_usuario FROM usuario WHERE id_legajo = ?"

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(sql_agarrar_numero_tickets)
        ticket_cantidad = cursor.fetchone()[0] + 1

        cursor.execute(sql_nombre_usuario, (id_legajo,))
        usuario =  cursor.fetchone()[0]
    return ticket_cantidad, usuario


def database_ticket_ingresar(id_legajo, sector, problema, descripcion):

    sql = "INSERT INTO ticket (id_legajo, sector, problema, descripcion) VALUES (?, ?, ?, ?)"

    with sqlite3.connect("muni.db") as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (id_legajo, sector, problema, descripcion))
        conn.commit()

        id_ticket = cursor.lastrowid
        return id_ticket


