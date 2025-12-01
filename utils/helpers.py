# utils/helpers.py
"""
Funciones auxiliares para interacción con el usuario
y manejo simple de mensajes en consola.
"""

from typing import Optional

# Intentamos usar colorama (opcional)
try:
    from colorama import Fore, Style, init as colorama_init

    colorama_init(autoreset=True)
except ImportError:  # Si no está instalado, definimos "colores" vacíos
    class _Dummy:
        RESET_ALL = ""
        RED = GREEN = CYAN = YELLOW = ""

    Fore = Style = _Dummy()  # type: ignore


def imprimir_titulo(texto: str) -> None:
    """Muestra un título destacado."""
    print(f"\n{Fore.CYAN}{'-' * 60}")
    print(f"{Fore.CYAN}{texto}")
    print(f"{Fore.CYAN}{'-' * 60}{Style.RESET_ALL}")


def imprimir_ok(mensaje: str) -> None:
    """Muestra un mensaje de éxito."""
    print(f"{Fore.GREEN}[OK] {mensaje}{Style.RESET_ALL}")


def imprimir_error(mensaje: str) -> None:
    """Muestra un mensaje de error."""
    print(f"{Fore.RED}[ERROR] {mensaje}{Style.RESET_ALL}")


def imprimir_info(mensaje: str) -> None:
    """Muestra un mensaje informativo."""
    print(f"{Fore.YELLOW}[INFO] {mensaje}{Style.RESET_ALL}")



def pedir_no_vacio(mensaje: str) -> str:
    """Pide un texto obligatorio."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        imprimir_error("El valor no puede estar vacío.")


def pedir_int(mensaje: str) -> int:
    """Pide un entero válido."""
    while True:
        dato = input(mensaje).strip()
        try:
            return int(dato)
        except ValueError:
            imprimir_error("Debes ingresar un número entero.")


def pedir_float(mensaje: str) -> float:
    """Pide un número real válido."""
    while True:
        dato = input(mensaje).strip()
        try:
            return float(dato)
        except ValueError:
            imprimir_error("Debes ingresar un número (puede tener decimales).")


def pausar() -> None:
    """Espera a que la persona presione Enter."""
    input("\nPresiona ENTER para continuar...")
