def show_missions(missions):
    print("=== Каталог космических миссий ===\n")

    for number, mission in enumerate(missions, start=1):
        print(f"{number}. {mission['name']}")
        print(f"  Год запуска: {mission['year']}")
        print(f"  Направление: {mission['direction']}\n")


def poisk(missions, direction):
    direction = direction.strip().lower()

    found_missions = [
        mission
        for mission in missions
        if mission["direction"].strip().lower() == direction
    ]

    return found_missions