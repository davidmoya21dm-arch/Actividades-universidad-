# Importamos Rich para mejorar la salida en consola
from rich.console import Console
from rich.table import Table

# Añadimos los datos de entrada
precio_base = 8.0
edad = int(input("¿Qué edad tienes? "))
cantidad_entradas = int(input("¿Cuántas entradas deseas comprar? "))
presupuesto = float(input("¿Cuál es tu presupuesto disponible? "))

# Definimos los porcentajes de descuentos
if edad < 12:
    porcentaje_descuento = 50
elif edad >= 65:
    porcentaje_descuento = 25
else:
    porcentaje_descuento = 0

# Cálculos de precios
descuento_entrada = precio_base * (porcentaje_descuento / 100)
precio_entrada = precio_base - descuento_entrada
total = precio_entrada * cantidad_entradas

# Presentación de resultados con Rich
console = Console()
console.print("\n[bold cyan]Cálculo de entradas de cine[/bold cyan]\n")

tabla = Table()
tabla.add_column("Concepto", style="cyan")
tabla.add_column("Valor", justify="right")

tabla.add_row("Edad", f"{edad} años")
tabla.add_row("Cantidad de entradas", str(cantidad_entradas))
tabla.add_row("Precio base por entrada", f"{precio_base:.2f} EUR")
tabla.add_row("Descuento aplicado", f"{porcentaje_descuento}%")
tabla.add_row("Precio por entrada con descuento", f"{precio_entrada:.2f} EUR")
tabla.add_row("Descuento por entrada", f"{descuento_entrada:.2f} EUR")
tabla.add_row("Presupuesto", f"{presupuesto:.2f} EUR")
tabla.add_row("Total a pagar", f"{total:.2f} EUR")

console.print(tabla)

# Comprobamos si el presupuesto es suficiente
if presupuesto >= total:
    sobra = presupuesto - total
    console.print(f"[bold green]Puedes comprar las entradas. Sobran {sobra:.2f} EUR[/bold green]")
else:
    falta = total - presupuesto
    console.print(f"[bold red]No tienes suficiente dinero. Faltan {falta:.2f} EUR[/bold red]")