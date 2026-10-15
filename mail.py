from tasks import *

projects = [
    "Создать проэкт",
    "Написать фунцию",
    "Сделать коммит"
]

new_task = input("Введите новую задачу: ")
add_task(projects, new_task)

show_tasks(projects)