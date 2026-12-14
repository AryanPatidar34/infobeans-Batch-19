from rich import print
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import track
import time
def print_message():
    print("[bold red]Jay Shri Ram[/bold red]")
def message():
    print("[bold red]india")
    print("[bold white]is")
    print("[bold green]Great")
    print()
    print("[italic]python[/italic]")
    print("[underline]example[/underline]")
def console_ex():
    console=Console()
    #console.print("Hello",style="bold green")
    table=Table()
    table.add_column("Name")
    table.add_column("Age")
    table.add_column("Address")

    table.add_row("Aryan","21","indore")
    table.add_row("shimran","20","bhopal")

    console.print(table)
def panel_ex():
   console=Console()
   console.print(Panel("Welcome To Python"))
def progress():
    for i in track(range(10)):
        time.sleep(5)