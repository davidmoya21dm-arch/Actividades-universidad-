# Importamos las herramientas de Rich
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, IntPrompt

# Creamos la consola y las listas paralelas (misma posición = mismo producto)
console = Console()
productos = ["Café", "Bocadillo", "Zumo"]
precios = [1.50, 3.00, 2.00]
cantidades = []

# Pedimos el nombre del cliente
nombre_cliente = Prompt.ask("¿Cual es su nombre?")

# Recorremos los productos para pedir las cantidades
for i in range(len(productos)):
    console.print(f"Producto: {productos[i]} - Precio: {precios[i]:.2f} EUR")
    cantidad = IntPrompt.ask(f"¿Cuántos {productos[i]} desea?", default=0)
    cantidades.append(cantidad)

# Calculamos el subtotal recorriendo los productos
subtotal = 0.0
for i in range(len(productos)):
    importe = cantidades[i] * precios[i]
    subtotal = subtotal + importe

# Decidimos el porcentaje de descuento y calculamos el total
if subtotal >= 10:
    porcentaje_descuento = 10
else:
    porcentaje_descuento = 0

descuento = subtotal * porcentaje_descuento / 100
total = subtotal - descuento

# presentación del recibo con Rich
console.print(f"\n[bold cyan]Recibo de cafetería - Cliente: {nombre_cliente}[/bold cyan]\n")

tabla = Table()
tabla.add_column("Producto", style="cyan")
tabla.add_column("Precio", justify ="right")
tabla.add_column("Cantidad", justify ="right")
tabla.add_column("Importe", justify ="right")

for i in range(len(productos)):
    importe = precios[i] * cantidades[i]
    tabla.add_row(
        productos[i],
        f"{precios[i]:.2f} EUR",
        str(cantidades[i]),
        f"{importe:.2f} EUR"
    )
console.print(tabla)

# Mostramos el resumen de importes
console.print(f"Subtotal: {subtotal:.2f} EUR")
console.print(f"Descuento ({porcentaje_descuento}%): {descuento:.2f} EUR")
console.print(f"[bold]Total: {total:.2f} EUR[/bold]\n")

# Mensaje final según el resultado del pedido
if subtotal == 0:
    console.print("[bold yellow]No ha seleccionado productos.[/bold yellow]")
elif subtotal >= 10:
    console.print("[bold green]Se ha aplicado un descuento del 10%.[/bold green]")
else:
    console.print("[bold blue]El descuento se aplica a partir de 10 EUR.[/bold blue]")