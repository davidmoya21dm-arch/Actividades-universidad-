from pathlib import Path
import random

from faker import Faker
import pandas as pd
from rich.console import Console
from rich.table import Table
from rich.prompt import Confirm, IntPrompt, Prompt

# Constantes del programa
TALLERES = ["Python", "Robótica", "Impresión 3D"]
COLUMNAS = ["id", "nombre", "email", "taller"]
RUTA_CSV = (Path(__file__).resolve().parent / "datos_csv" / "talleres.csv")

console = Console()


def generar_inscripciones(cantidad):
    """Genera un DataFrame con inscripciones ficticias en español usando Faker."""
    faker = Faker("es_ES")
    registros = []

    for identificador in range(1, cantidad + 1):
        registro = {
            "id": identificador,
            "nombre": faker.name(),
            "email": faker.email(),
            "taller": random.choice(TALLERES)
        }
        registros.append(registro)

    return pd.DataFrame(registros, columns=COLUMNAS)


def mostrar_inscripciones(datos):
    """Muestra las inscripciones en una tabla usando Rich o un aviso si no hay datos."""

    if datos.empty:
        console.print("[bold yellow]No hay inscripciones para mostrar.[/bold yellow]")
        return

    tabla = Table(title="Inscripciones a Talleres")
    tabla.add_column("ID", justify="right", style="cyan")
    tabla.add_column("Nombre", style="white")
    tabla.add_column("Email", style="green")
    tabla.add_column("Taller", style="magenta")

    for _, fila in datos.iterrows():
        tabla.add_row(
            str(fila["id"]),
            fila["nombre"],
            fila["email"],
            fila["taller"])

    console.print(tabla)
    console.print(f"[bold green]Total de inscripciones: {len(datos)}[/bold green]")


def guardar_datos(datos, ruta):
    """Guarda el DataFrame en un CSV con codificación UTF-8 y sin índice."""
    try:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        datos_limpios = datos.copy()
        for col in ["nombre", "email", "taller"]:
            datos_limpios[col] = datos_limpios[col].apply(
                lambda x: x.encode("utf-8", "surrogateescape").decode("utf-8", "replace")
                if isinstance(x, str) else x
            )
        datos_limpios.to_csv(ruta, index=False, encoding="utf-8-sig")

        return True
    except Exception as e:
        console.print(f"[bold red]Error al guardar los datos: {e}[/bold red]")
        return False


def cargar_datos(ruta):
    """lee el CSV, valida las columnas y devuelve un DataFrame."""
    try:
        datos = pd.read_csv(ruta, encoding="utf-8-sig")
        if list(datos.columns) != COLUMNAS:
            console.print("[bold red]El archivo CSV no tiene las columnas esperadas.[/bold red]")
            return None
        return datos
    except (OSError, pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        console.print(f"[bold red]Error al cargar el archivo:{error}[/bold red]")
        return None


def pedir_texto_no_vacio(mensaje):
    """Solicita un texto con Rich y repite la pregunta si queda vacío."""
    while True:
        texto = Prompt.ask(mensaje).strip()
        if texto:
            return texto
        console.print("[bold red]Este campo no puede estar vacío.[/bold red]")


def anadir_inscripcion(datos):
    """Solicita los datos de una nueva inscripción y devuelve el DataFrame actualizado."""
    nombre = pedir_texto_no_vacio("Nombre y apellidos")
    email = pedir_texto_no_vacio("Correo electrónico")
    taller = Prompt.ask("Taller", choices=TALLERES)

    if datos.empty:
        nuevo_id = 1
    else:
        nuevo_id = int(datos["id"].max()) + 1

    nueva_fila = pd.DataFrame([{
        "id": nuevo_id,
        "nombre": nombre,
        "email": email,
        "taller": taller
    }], columns=COLUMNAS)
    datos_actualizados = pd.concat([datos, nueva_fila], ignore_index=True)
    console.print(f"[bold green]Inscripción añadida con ID {nuevo_id}.[/bold green]")
    return datos_actualizados


def filtrar_por_taller(datos, taller):
    """Devuelve un DataFrame filtrado por el taller sin modificar el original."""
    return datos[datos["taller"] == taller]


def eliminar_inscripcion(datos, identificador):
    """Elimina una inscripción con el ID y indicado sin renumerar las restantes."""
    if identificador not in datos["id"].values:
        console.print(f"[bold yellow]No existe una inscripción con ID {identificador}.[/bold yellow]")
        return datos

    datos_actualizados = datos[datos["id"] != identificador].reset_index(drop=True)
    console.print(f"[bold green]Inscripción con ID {identificador} eliminada.[/bold green]")
    return datos_actualizados


def mostrar_menu():
    """Muestra el menú principal y devuelve una opción válida."""
    console.print("\n[bold cyan] ===GESTIÓN DE TALLERES===[/bold cyan]")
    console.print("1. Listar todas las inscripciones")
    console.print("2. Añadir inscripción")
    console.print("3. Filtrar por taller")
    console.print("4. Dar de baja una inscripción por ID")
    console.print("5. Guardar datos en CSV")
    console.print("6. Recuperar datos del CSV")
    console.print("0. Salir")
    return Prompt.ask(
        "Elige una opción",
        choices=["0", "1", "2", "3", "4", "5", "6"],
    )


def main():
    """Coordina la carga inicial y el bucle principal del programa."""
    if RUTA_CSV.exists():
        datos = cargar_datos(RUTA_CSV)
        if datos is None:
            console.print("[bold yellow] Se iniciará con un listado vacío.[/bold yellow]")
            datos = pd.DataFrame(columns=COLUMNAS)
    else:
        datos = generar_inscripciones(5)

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            mostrar_inscripciones(datos)
        elif opcion == "2":
            datos = anadir_inscripcion(datos)
        elif opcion == "3":
            taller = Prompt.ask("Taller a filtrar", choices=TALLERES)
            filtrados = filtrar_por_taller(datos, taller)
            mostrar_inscripciones(filtrados)
        elif opcion == "4":
            identificador = IntPrompt.ask("ID de la inscripción a eliminar")
            datos = eliminar_inscripcion(datos, identificador)
        elif opcion == "5":
            if guardar_datos(datos, RUTA_CSV):
                console.print(f"[bold green]Datos guardados correctamente en {RUTA_CSV}[/bold green]")
        elif opcion == "6":
            if Confirm.ask("¿Seguro que quieres recuperar el CSV y perder los cambios actuales?"):
                recuperados = cargar_datos(RUTA_CSV)
                if recuperados is not None:
                    datos = recuperados
                    console.print(f"[bold green]Datos recuperados correctamente desde {RUTA_CSV}[/bold green]")
        elif opcion == "0":
            if Confirm.ask("¿Deseas guardar los cambios antes de salir?"):
                if not guardar_datos(datos, RUTA_CSV):
                    console.print(f"[bold yellow]No se pudieron guardar los datos en: {RUTA_CSV}[/bold yellow]")
                    continue
                console.print(f"[bold green]Datos guardados en: {RUTA_CSV}[/bold green]")
            console.print("[bold cyan]¡Hasta luego![/bold cyan]")
            break


if __name__ == "__main__":
    main()
