# ============================================
# Archivo: Dashboard.py
# Autor: Luis Moran
# Materia: Programación Orientada a Objetos
# Descripción:
# Este archivo fue adaptado para permitir la
# gestión básica de proyectos académicos
# mediante un menú interactivo en consola.
# ============================================

class Dashboard:
    """
    Clase Dashboard
    Permite gestionar proyectos de la materia POO
    """

    def __init__(self):
        # Lista donde se almacenan los proyectos
        self.proyectos = []

    def mostrar_menu(self):
        print("\n===== DASHBOARD POO =====")
        print("1. Agregar proyecto")
        print("2. Ver proyectos")
        print("3. Salir")

    def agregar_proyecto(self):
        """
        Permite agregar un nuevo proyecto
        """
        nombre = input("Ingrese el nombre del proyecto: ")
        self.proyectos.append(nombre)
        print("Proyecto agregado correctamente.")

    def mostrar_proyectos(self):
        """
        Muestra los proyectos registrados
        """
        if not self.proyectos:
            print("No hay proyectos registrados.")
        else:
            print("\nProyectos:")
            for i, p in enumerate(self.proyectos, 1):
                print(f"{i}. {p}")

    def ejecutar(self):
        """
        Controla el flujo del programa
        """
        while True:
            self.mostrar_menu()
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                self.agregar_proyecto()
            elif opcion == "2":
                self.mostrar_proyectos()
            elif opcion == "3":
                print("Saliendo del sistema...")
                break
            else:
                print("Opción no válida.")
if __name__ == "__main__":
    dashboard = Dashboard()
    dashboard.ejecutar()
