import sqlite3

class Sector:
    NOMBRE_BD = "microrred.db"

    def __init__(self, nombre, demanda_kwh, prioridad, id=None):
        self.id = id
        self.nombre = nombre
        self.demanda_kwh = demanda_kwh
        self.prioridad = prioridad

    @classmethod
    def inicializar_tabla(cls):
        conexion = sqlite3.connect(cls.NOMBRE_BD)
        cursor = conexion.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sectores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                demanda_kwh REAL NOT NULL,
                prioridad TEXT NOT NULL
            )
        """)
        conexion.commit()
        conexion.close()

    def guardar(self):
        if self.nombre == "":
            raise ValueError("El nombre del sector no puede estar vacío.")
        if self.demanda_kwh <= 0:
            raise ValueError("La demanda en kWh tiene que ser mayor a 0.")
        if self.prioridad != "Alta" and self.prioridad != "Media" and self.prioridad != "Baja":
            raise ValueError("Prioridad no válida (use Alta, Media o Baja).")

        conexion = sqlite3.connect(self.NOMBRE_BD)
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO sectores (nombre, demanda_kwh, prioridad)
            VALUES (?, ?, ?)
        """, (self.nombre, self.demanda_kwh, self.prioridad))
        conexion.commit()
        self.id = cursor.lastrowid
        conexion.close()
        print(f"Sector '{self.nombre}' registrado con éxito (ID: {self.id}).")

    @classmethod
    def listar_todos(cls, prioridad=None):
        conexion = sqlite3.connect(cls.NOMBRE_BD)
        cursor = conexion.cursor()
        if prioridad is None:
            cursor.execute("SELECT id, nombre, demanda_kwh, prioridad FROM sectores")
        else:
            cursor.execute(
                "SELECT id, nombre, demanda_kwh, prioridad FROM sectores WHERE prioridad = ?",
                (prioridad,)
            )
        filas = cursor.fetchall()
        conexion.close()

        sectores = []
        for fila in filas:
            sectores.append(cls(fila[1], fila[2], fila[3], fila[0]))
        return sectores

    def actualizar(self, nueva_demanda=None, nueva_prioridad=None):
        if nueva_demanda is not None:
            if nueva_demanda <= 0:
                raise ValueError("La demanda en kWh tiene que ser mayor a 0.")
            self.demanda_kwh = nueva_demanda

        if nueva_prioridad is not None:
            if nueva_prioridad != "Alta" and nueva_prioridad != "Media" and nueva_prioridad != "Baja":
                raise ValueError("Prioridad no válida (use Alta, Media o Baja).")
            self.prioridad = nueva_prioridad

        conexion = sqlite3.connect(self.NOMBRE_BD)
        cursor = conexion.cursor()
        cursor.execute("""
            UPDATE sectores
            SET demanda_kwh = ?, prioridad = ?
            WHERE id = ?
        """, (self.demanda_kwh, self.prioridad, self.id))
        conexion.commit()
        conexion.close()
        print(f"Sector ID {self.id} actualizado correctamente.")

    def eliminar(self):
        conexion = sqlite3.connect(self.NOMBRE_BD)
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM sectores WHERE id = ?", (self.id,))
        conexion.commit()
        conexion.close()
        print(f"Sector '{self.nombre}' eliminado de la base de datos.")

    @classmethod
    def obtener_demanda_total(cls):
        conexion = sqlite3.connect(cls.NOMBRE_BD)
        cursor = conexion.cursor()
        cursor.execute("SELECT SUM(demanda_kwh) FROM sectores")
        resultado = cursor.fetchall()[0][0]
        conexion.close()
        if resultado is None:
            return 0.0
        else:
            return resultado