class task:
    def __init__(self, id, description, completed=False):
        self.id = id
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        return f"Task {self.id}: {self.description} - {status}"
    
class TaskManager:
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
        return new_task

    def complete_task(self, id):
        for task in self.tasks:
            if task.id == id:
                task.completed = True
                return task
        return None

    
    def delete_task(self, id):
        for task in self.tasks:
            if task.id == id:
                self.tasks.remove(task)
                return task
        return None
    
    def get_all_tasks(self):
        return self.tasks