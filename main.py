# main.py
"""
Aplicación de inventario en consola.
Permite CRUD sobre productos usando SQLite.
"""

from config import DEFAULT_STOCK_LIMIT
from utils import db_manager
from utils.helpers import (
    imprimir_titulo,
    imprimir_ok,
    imprimir_error,
    imprimir_info,
    pedir_no_vacio,
    pedir_int,
    pedir_float,
    pausar,
)

# ---------- FUNCIONES DE INTERFAZ ----------


def mostrar_menu() -> None:
    """Muestra el menú principal."""
    imprimir_titulo("Menú principal - Inventario de productos")
    print("1. Registrar nuevo producto")
    print("2. Ver todos los productos")
    print("3. Buscar producto por ID")
    print("4. Actualizar producto por ID")
    print("5. Eliminar producto por ID")
    print("6. Buscar por nombre o categoría")
    print(f"7. Reporte de bajo stock (<= límite)")
    print("0. Salir")


def mostrar_producto(fila) -> None:
    """Imprime una fila de producto en formato legible."""
    if not fila:
        imprimir_info("No se encontró el producto.")
        return

    id_, nombre, descripcion, cantidad, precio, categoria = fila
    print(f"\nID: {id_}")
    print(f"Nombre: {nombre}")
    print(f"Descripción: {descripcion}")
    print(f"Cantidad: {cantidad}")
    print(f"Precio: ${precio:.2f}")
    print(f"Categoría: {categoria}")


def mostrar_tabla_productos(filas) -> None:
    """Muestra una lista de productos en forma de tabla simple."""
    if not filas:
        imprimir_info("No hay productos para mostrar.")
        return

    print("\nID  | Nombre                 | Cant | Precio    | Categoría")
    print("-" * 60)
    for fila in filas:
        id_, nombre, descripcion, cantidad, precio, categoria = fila
        print(
            f"{id_:<3} | {nombre[:20]:<20} | {cantidad:<5} | "
            f"${precio:>8.2f} | {categoria}"
        )


# ---------- OPCIONES DEL MENÚ ----------


def opcion_registrar_producto() -> None:
    imprimir_titulo("Registrar nuevo producto")
    nombre = pedir_no_vacio("Nombre: ")
    descripcion = input("Descripción (opcional): ")
    cantidad = pedir_int("Cantidad: ")
    precio = pedir_float("Precio: ")
    categoria = input("Categoría: ")

    producto_id = db_manager.crear_producto(
        nombre, descripcion, cantidad, precio, categoria
    )
    if producto_id is not None:
        imprimir_ok(f"Producto creado con ID {producto_id}.")
    pausar()


def opcion_ver_todos() -> None:
    imprimir_titulo("Listado de productos")
    filas = db_manager.obtener_todos()
    mostrar_tabla_productos(filas)
    pausar()


def opcion_buscar_por_id() -> None:
    imprimir_titulo("Buscar producto por ID")
    producto_id = pedir_int("ID del producto: ")
    fila = db_manager.obtener_por_id(producto_id)
    mostrar_producto(fila)
    pausar()


def opcion_actualizar_producto() -> None:
    imprimir_titulo("Actualizar producto por ID")
    producto_id = pedir_int("ID del producto a actualizar: ")
    fila = db_manager.obtener_por_id(producto_id)

    if not fila:
        imprimir_error("No existe un producto con ese ID.")
        pausar()
        return

    imprimir_info("Deja el campo vacío para mantener el valor actual.\n")
    _, nombre_act, desc_act, cant_act, precio_act, cat_act = fila

    nombre = input(f"Nombre [{nombre_act}]: ").strip() or nombre_act
    descripcion = input(f"Descripción [{desc_act}]: ").strip() or desc_act

    cant_input = input(f"Cantidad [{cant_act}]: ").strip()
    cantidad = cant_act if cant_input == "" else int(cant_input)

    precio_input = input(f"Precio [{precio_act}]: ").strip()
    precio = precio_act if precio_input == "" else float(precio_input)

    categoria = input(f"Categoría [{cat_act}]: ").strip() or cat_act

    ok = db_manager.actualizar_producto(
        producto_id, nombre, descripcion, cantidad, precio, categoria
    )
    if ok:
        imprimir_ok("Producto actualizado correctamente.")
    else:
        imprimir_error("No se pudo actualizar el producto.")
    pausar()


def opcion_eliminar_producto() -> None:
    imprimir_titulo("Eliminar producto por ID")
    producto_id = pedir_int("ID del producto a eliminar: ")

    fila = db_manager.obtener_por_id(producto_id)
    if not fila:
        imprimir_error("No existe un producto con ese ID.")
        pausar()
        return

    mostrar_producto(fila)
    confirmar = input("\n¿Seguro que deseas eliminarlo? (s/n): ").strip().lower()
    if confirmar == "s":
        ok = db_manager.eliminar_producto(producto_id)
        if ok:
            imprimir_ok("Producto eliminado.")
        else:
            imprimir_error("No se pudo eliminar el producto.")
    else:
        imprimir_info("Operación cancelada.")
    pausar()


def opcion_buscar_nombre_categoria() -> None:
    imprimir_titulo("Buscar por nombre o categoría")
    texto = pedir_no_vacio("Texto a buscar: ")
    filas = db_manager.buscar_por_nombre_o_categoria(texto)
    mostrar_tabla_productos(filas)
    pausar()


def opcion_reporte_bajo_stock() -> None:
    imprimir_titulo("Reporte de productos con bajo stock")
    print(f"(Presiona ENTER para usar el límite por defecto: {DEFAULT_STOCK_LIMIT})")
    dato = input("Límite de cantidad: ").strip()
    limite = DEFAULT_STOCK_LIMIT if dato == "" else int(dato)

    filas = db_manager.productos_bajo_stock(limite)
    if filas:
        imprimir_info(f"Productos con cantidad <= {limite}:")
    mostrar_tabla_productos(filas)
    pausar()


# ---------- FUNCIÓN PRINCIPAL ----------


def main() -> None:
    """Punto de entrada de la app."""
    db_manager.inicializar_db()

    while True:
        mostrar_menu()
        opcion = input("\nElige una opción: ").strip()

        if opcion == "1":
            opcion_registrar_producto()
        elif opcion == "2":
            opcion_ver_todos()
        elif opcion == "3":
            opcion_buscar_por_id()
        elif opcion == "4":
            opcion_actualizar_producto()
        elif opcion == "5":
            opcion_eliminar_producto()
        elif opcion == "6":
            opcion_buscar_nombre_categoria()
        elif opcion == "7":
            opcion_reporte_bajo_stock()
        elif opcion == "0":
            imprimir_info("Saliendo de la aplicación. ¡Hasta luego!")
            break
        else:
            imprimir_error("Opción inválida.")
            pausar()


if __name__ == "__main__":
    main()
