class TodoList:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add(self, title):
        if not isinstance(title, str):
            return None
        title = title.strip()
        if not title or any(task['title'] == title for task in self.tasks):
            return None
        task_id = self.next_id
        self.next_id += 1
        self.tasks.append({'id': task_id, 'title': title, 'completed': False})
        return task_id

    def complete(self, task_id):
        if not isinstance(task_id, int) or task_id <= 0:
            return False
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = True
                return True
        return False

    def remove(self, task_id):
        if not isinstance(task_id, int) or task_id <= 0:
            return False
        for index, task in enumerate(self.tasks):
            if task['id'] == task_id:
                self.tasks.pop(index)
                return True
        return False

    def view(self):
        return [task.copy() for task in self.tasks]


if __name__ == '__main__':
    todo = TodoList()
    todo.add('Math homework')
    todo.add('Read chapter 3')
    todo.complete(1)
    print(todo.view())
