class TodoList {
    constructor() {
        this.tasks = [];
        this.nextId = 1;
    }

    add(title) {
        if (typeof title !== 'string') return null;
        title = title.trim();
        if (!title || this.tasks.some(task => task.title === title)) return null;
        const id = this.nextId++;
        this.tasks.push({ id, title, completed: false });
        return id;
    }

    complete(taskId) {
        if (!Number.isInteger(taskId) || taskId <= 0) return false;
        const task = this.tasks.find(task => task.id === taskId);
        if (!task) return false;
        task.completed = true;
        return true;
    }

    remove(taskId) {
        if (!Number.isInteger(taskId) || taskId <= 0) return false;
        const index = this.tasks.findIndex(task => task.id === taskId);
        if (index === -1) return false;
        this.tasks.splice(index, 1);
        return true;
    }

    view() {
        return this.tasks.map(task => ({ ...task }));
    }
}

module.exports = TodoList;

if (require.main === module) {
    const todo = new TodoList();
    todo.add('Math homework');
    todo.add('Read chapter 3');
    todo.complete(1);
    console.log(todo.view());
}
