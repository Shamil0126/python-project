def show_tasks(tasks):
    print("== Список задач ==")
    for n, t in enumerate(tasks, start=1):
        print(f"{n}. {t}")

def add_task(tasks, name):
    tasks.append(name)
    print(f"Задача добавлена: {name}")