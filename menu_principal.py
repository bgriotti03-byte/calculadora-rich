#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Menú Principal con Calculadora Básica
Un menú interactivo con colores usando Rich para la terminal
"""

import os
import sys
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.text import Text
from rich import box

class MenuPrincipal:
    def __init__(self):
        self.console = Console()
        self.ejecutando = True
        
    def limpiar_pantalla(self):
        """Limpia la pantalla de la terminal"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def mostrar_titulo(self):
        """Muestra el título principal del menú"""
        titulo = Text("CALCULADORA BASICA", style="bold magenta")
        self.console.print(Panel(
            titulo,
            style="cyan",
            box=box.DOUBLE,
            padding=(1, 2)
        ))
        self.console.print("\n[bold white]¡Bienvenido! Selecciona una opcion del menu:\n")
    
    def mostrar_opciones(self):
        """Muestra las opciones disponibles del menú"""
        opciones = [
            "[green]1.[/green] [white]Suma",
            "[green]2.[/green] [white]Resta", 
            "[green]3.[/green] [white]Multiplicacion",
            "[green]4.[/green] [white]Division",
            "[green]5.[/green] [white]Mostrar Estilos Rich",
            "[red]0.[/red] [white]Salir"
        ]
        
        for opcion in opciones:
            self.console.print(f"  {opcion}")
        self.console.print()
    
    def obtener_opcion(self):
        """Obtiene la opción seleccionada por el usuario"""
        try:
            opcion = Prompt.ask(
                "[yellow]Ingresa tu opción",
                choices=["0", "1", "2", "3", "4", "5"],
                default="1"
            )
            return int(opcion)
        except KeyboardInterrupt:
            return 0
    
    def obtener_numeros(self):
        """Obtiene dos números del usuario"""
        try:
            num1 = float(Prompt.ask("[white]Ingresa el primer número"))
            num2 = float(Prompt.ask("[white]Ingresa el segundo número"))
            return num1, num2
        except ValueError:
            self.console.print("[red]Error: Ingresa números válidos")
            return None, None
        except KeyboardInterrupt:
            return None, None
    
    def suma(self):
        """Función de suma"""
        self.limpiar_pantalla()
        self.console.print(Panel(
            "[bold magenta]OPERACION DE SUMA",
            style="cyan",
            box=box.ROUNDED
        ))
        
        num1, num2 = self.obtener_numeros()
        if num1 is not None and num2 is not None:
            resultado = num1 + num2
            self.console.print(f"\n[green]Resultado: {num1} + {num2} = {resultado}")
        
        self.pausa()
    
    def resta(self):
        """Función de resta"""
        self.limpiar_pantalla()
        self.console.print(Panel(
            "[bold magenta]OPERACION DE RESTA",
            style="cyan",
            box=box.ROUNDED
        ))
        
        num1, num2 = self.obtener_numeros()
        if num1 is not None and num2 is not None:
            resultado = num1 - num2
            self.console.print(f"\n[green]Resultado: {num1} - {num2} = {resultado}")
        
        self.pausa()
    
    def multiplicacion(self):
        """Función de multiplicación"""
        self.limpiar_pantalla()
        self.console.print(Panel(
            "[bold magenta]OPERACION DE MULTIPLICACION",
            style="cyan",
            box=box.ROUNDED
        ))
        
        num1, num2 = self.obtener_numeros()
        if num1 is not None and num2 is not None:
            resultado = num1 * num2
            self.console.print(f"\n[green]Resultado: {num1} × {num2} = {resultado}")
        
        self.pausa()
    
    def division(self):
        """Función de división"""
        self.limpiar_pantalla()
        self.console.print(Panel(
            "[bold magenta]OPERACION DE DIVISION",
            style="cyan",
            box=box.ROUNDED
        ))
        
        num1, num2 = self.obtener_numeros()
        if num1 is not None and num2 is not None:
            if num2 != 0:
                resultado = num1 / num2
                self.console.print(f"\n[green]Resultado: {num1} ÷ {num2} = {resultado}")
            else:
                self.console.print("[red]Error: No se puede dividir por cero")
        
        self.pausa()
    
    def mostrar_estilos_rich(self):
        """Función para mostrar los estilos disponibles de Rich"""
        self.limpiar_pantalla()
        self.console.print(Panel(
            "[bold magenta]DEMOSTRACION DE ESTILOS RICH",
            style="cyan",
            box=box.DOUBLE
        ))
        
        # Tabla de colores
        tabla = Table(title="Colores Disponibles", box=box.ROUNDED)
        tabla.add_column("Color", style="cyan")
        tabla.add_column("Ejemplo", style="white")
        
        colores = [
            ("red", "Texto en rojo"),
            ("green", "Texto en verde"),
            ("blue", "Texto en azul"),
            ("yellow", "Texto en amarillo"),
            ("magenta", "Texto en magenta"),
            ("cyan", "Texto en cian"),
            ("white", "Texto en blanco"),
        ]
        
        for color, ejemplo in colores:
            tabla.add_row(color, f"[{color}]{ejemplo}[/{color}]")
        
        self.console.print(tabla)
        
        # Paneles de ejemplo
        self.console.print("\n[bold]Ejemplos de Paneles:")
        
        self.console.print(Panel(
            "[green]Este es un panel con estilo verde",
            title="Panel Verde",
            border_style="green"
        ))
        
        self.console.print(Panel(
            "[blue]Este es un panel con estilo azul",
            title="Panel Azul", 
            border_style="blue"
        ))
        
        self.pausa()
    
    def pausa(self, mensaje="Presiona Enter para continuar..."):
        """Pausa la ejecución hasta que el usuario presione Enter"""
        Prompt.ask(f"\n[cyan]{mensaje}")
    
    def ejecutar_opcion(self, opcion):
        """Ejecuta la opción seleccionada"""
        if opcion == 1:
            self.suma()
        elif opcion == 2:
            self.resta()
        elif opcion == 3:
            self.multiplicacion()
        elif opcion == 4:
            self.division()
        elif opcion == 5:
            self.mostrar_estilos_rich()
        elif opcion == 0:
            self.salir()
        else:
            self.console.print("[red]Error: Opción no válida. Intenta de nuevo.")
    
    def salir(self):
        """Función para salir del programa"""
        self.limpiar_pantalla()
        self.console.print(Panel(
            "[bold yellow]¡Gracias por usar la calculadora!\n[cyan]Hasta la proxima!",
            style="green",
            box=box.DOUBLE
        ))
        self.ejecutando = False
    
    def ejecutar(self):
        """Función principal que ejecuta el menú"""
        while self.ejecutando:
            self.limpiar_pantalla()
            self.mostrar_titulo()
            self.mostrar_opciones()
            opcion = self.obtener_opcion()
            self.ejecutar_opcion(opcion)

def main():
    """Función principal del programa"""
    try:
        menu = MenuPrincipal()
        menu.ejecutar()
    except KeyboardInterrupt:
        console = Console()
        console.print("\n[red]Programa interrumpido por el usuario.")
        sys.exit(0)
    except Exception as e:
        console = Console()
        console.print(f"\n[red]Error inesperado: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
