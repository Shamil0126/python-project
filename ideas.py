def show_ideas(ideas):
    for index, idea in enumerate(ideas, 1):
        print(f"{index}. Название: {idea['name']} | Тема: {idea['topic']} | Сложность: {idea['difficulty']}")


def add_idea(ideas, name, topic, difficulty):
    new_idea = {
        "name": name,
        "topic": topic,
        "difficulty": difficulty
    }
    ideas.append(new_idea)
    print("Идея успешно добавлена!")