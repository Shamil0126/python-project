from ideas import show_ideas, add_idea

ideas_list = [
    {"name": "Telegram-бот для учета финансов", "topic": "Программирование", "difficulty": "Средняя"},
    {"name": "Умная теплица на Arduino", "topic": "IoT", "difficulty": "Сложная"},
    {"name": "Сайт-портфолио", "topic": "Веб-разработка", "difficulty": "Простая"}
]

print("Текущий список идей:")
show_ideas(ideas_list)

answer = input("\nХотите добавить новую идею? (да/нет): ").strip().lower()

if answer == "да":
    name = input("Введите название идеи: ")
    topic = input("Введите тему: ")
    difficulty = input("Введите сложность: ")

    add_idea(ideas_list, name, topic, difficulty)

    print("\nОбновленный список идей:")
    show_ideas(ideas_list)
else:
    print("Хорошо, до свидания!")