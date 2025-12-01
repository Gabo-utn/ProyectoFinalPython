# utils/db_manager.py
"""
Módulo responsable de todo el acceso a la base de datos.
Usa sqlite3 y funciones simples para CRUD.
"""

import sqlite3
from typing import List, Optional, Tuple, Any

from utils.helpers import imprimir_error
from config import BD_NAME, TABLE_NAME


def conectar_db() -> sqlite3.Connection:
    """Devuelve una conexión a la base de datos."""
    return sqlite3.connect(BD_NAME)


def inicializar_db() -> None:
    """Crea la tabla de productos si no existe."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"""
            CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT
            );
            """
            cursor.execute(sql)
    except sqlite3.Error as e:
        imprimir_error(f"Error al inicializar la base de datos: {e}")


# ---------- OPERACIONES CRUD ----------


def crear_producto(
    nombre: str,
    descripcion: str,
    cantidad: int,
    precio: float,
    categoria: str,
) -> Optional[int]:
    """Inserta un nuevo producto y devuelve su ID."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"""
            INSERT INTO {TABLE_NAME} (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?);
            """
            cursor.execute(sql, (nombre, descripcion, cantidad, precio, categoria))
            conn.commit()
            return cursor.lastrowid
    except sqlite3.Error as e:
        imprimir_error(f"Error al crear producto: {e}")
        return None


def obtener_todos() -> List[Tuple[Any, ...]]:
    """Devuelve todos los productos."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"SELECT * FROM {TABLE_NAME} ORDER BY id;"
            cursor.execute(sql)
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"Error al obtener productos: {e}")
        return []


def obtener_por_id(producto_id: int) -> Optional[Tuple[Any, ...]]:
    """Devuelve un producto por ID o None si no existe."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"SELECT * FROM {TABLE_NAME} WHERE id = ?;"
            cursor.execute(sql, (producto_id,))
            return cursor.fetchone()
    except sqlite3.Error as e:
        imprimir_error(f"Error al buscar producto: {e}")
        return None


def actualizar_producto(
    producto_id: int,
    nombre: str,
    descripcion: str,
    cantidad: int,
    precio: float,
    categoria: str,
) -> bool:
    """Actualiza un producto por ID. Devuelve True si se actualizó."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"""
            UPDATE {TABLE_NAME}
            SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
            WHERE id = ?;
            """
            cursor.execute(
                sql,
                (nombre, descripcion, cantidad, precio, categoria, producto_id),
            )
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        imprimir_error(f"Error al actualizar producto: {e}")
        return False


def eliminar_producto(producto_id: int) -> bool:
    """Elimina un producto por ID. Devuelve True si se eliminó."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"DELETE FROM {TABLE_NAME} WHERE id = ?;"
            cursor.execute(sql, (producto_id,))
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        imprimir_error(f"Error al eliminar producto: {e}")
        return False


def buscar_por_nombre_o_categoria(texto: str) -> List[Tuple[Any, ...]]:
    """Búsqueda simple por nombre o categoría (LIKE '%texto%')."""
    like = f"%{texto}%"
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"""
            SELECT * FROM {TABLE_NAME}
            WHERE nombre LIKE ? OR categoria LIKE ?
            ORDER BY id;
            """
            cursor.execute(sql, (like, like))
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"Error en la búsqueda: {e}")
        return []


def productos_bajo_stock(limite: int) -> List[Tuple[Any, ...]]:
    """Devuelve productos con cantidad <= limite."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"""
            SELECT * FROM {TABLE_NAME}
            WHERE cantidad <= ?
            ORDER BY cantidad ASC;
            """
            cursor.execute(sql, (limite,))
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"Error al obtener productos con bajo stock: {e}")
        return []
