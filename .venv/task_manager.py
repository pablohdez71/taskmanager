import json


class task:
    def __init__(self, id, description, completed=False):
        self.id = id
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        return f"Task {self.id}: {self.description} - {status}"
    
class TaskManager:

    FILENAME = "tasks.json"

    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def list_tasks(self):
        if not self.tasks:
            print("No tasks available.")
        else:   
            for task in self.tasks:
                print(task)
            
    def add_task(self, description):
        new_task = task(self.next_id, description)
        self.tasks.append(new_task)
        self.next_id += 1
        self.save_tasks() # Guardamos las tareas cada vez que se agrega una nueva
        return new_task

    def complete_task(self, id):
        for task in self.tasks:
            if task.id == id:
                task.completed = True
                self
                return task
        return None

    
    def delete_task(self, id):
        for task in self.tasks:
            if task.id == id:
                self.tasks.remove(task)
                return task # Devolvemos la tarea eliminada para confirmar que se ha eliminado correctamente
                self.save_tasks() # Guardamos las tareas cada vez que se elimina una tarea
        return None
    
    def get_all_tasks(self):
        return self.tasks
    
    def load_tasks(self):
        try: # Intentamos abrir el archivo para cargar las tareas
            with open(self.FILENAME, "r") as file:  # Abrimos el archivo en modo lectura
                data = json.load(file) # Cargamos el contenido del archivo como una lista de diccionarios
                self.tasks = [task(**item) for item in data]    # Convertimos cada diccionario en una instancia de la clase task
                if self.tasks: # Si hay tareas cargadas, actualizamos el next_id para que sea un número mayor al ID más alto existente
                    self.next_id = max(task.id for task in self.tasks) + 1 # Actualizamos el next_id para que sea un número mayor al ID más alto existente
        except FileNotFoundError: # Si el archivo no existe, inicializamos con una lista vacía y next_id en 1
            self.tasks = []
            self.next_id = 1    

    def save_tasks(self): # Guardamos las tareas en un archivo JSON
        with open(self.FILENAME, "w") as file: # Abrimos el archivo en modo escritura
            json.dump([task.__dict__ for task in self.tasks], file, indent=4)   # Convertimos cada tarea en un diccionario usando __dict__ 
           #y guardamos la lista de diccionarios en el archivo JSON con una indentación de 4 espacios para mejorar la legibilidad

