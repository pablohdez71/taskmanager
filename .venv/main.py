# Importamos directamente la clase TaskManager del archivo task_manager.py
from task_manager import TaskManager

def print_menu():
    print("\n--- Gestor de Tareas Inteligente ---")
    print("1. Agregar Tarea")
    print("2. Ver Tareas")
    print("3. Completar Tarea")
    print("4. Eliminar Tarea")   
    print("5. Salir")
    print("-" * 36)

def main():
    # Como importamos "from task_manager import TaskManager", 
    # instanciamos la clase directamente así:
    manager = TaskManager()

    while True:
        print_menu() # Mostramos el menú en cada iteración
        choice = input("Seleccione una opción: ")   
        
        match choice:
            case "1":
                descripcion = input("Ingrese la descripción de la tarea: ")
                manager.add_task(descripcion)
                print("¡Tarea agregada con éxito!")

            case "2":
                print("\n--- Listado de Tareas ---")
                # Aquí llamaremos al método para mostrar tareas
                manager.list_tasks()

            case "3":
                try:
                    id_tarea = int(input("Ingrese el ID de la tarea a completar: "))
                    manager.complete_task(id_tarea)
                except ValueError:
                    print("Por favor, ingrese un número válido.")

            case "4":
                try:
                    id_tarea = int(input("Ingrese el ID de la tarea a eliminar: "))
                    manager.remove_task(id_tarea)
                except ValueError:
                    print("Por favor, ingrese un número válido.")

            case "5":
                print("¡Hasta luego! Saliendo...")
                break
                
            case _:
                print("Opción no válida. Intente de nuevo.")
        
if __name__ == "__main__":
    main()