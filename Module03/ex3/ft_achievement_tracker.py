import random
lst_of_succes = [
        "A Balanced Diet",
        "Free the End",
        "How Did We Get Here?",
        "Hero of the Village",
        "Return to Sender",
        "Not Today, Thank You",
        "Diamonds!",
        "The End… Again…",
        "Zombie Doctor",
        "Ice Bucket Challenge",
        "What a Deal!",
        "Stone Age",
        "Acquire Hardware",
        "We Need to Go Deeper",
        "Sweet Dreams",
        ]


def gen_player_achievements() -> set[str]:
    return set(random.sample(lst_of_succes, random.randint(6, 10)))


def main() -> None:
    print("=== Achievement Tracker System ===\n\n")
    steve = gen_player_achievements()
    alex = gen_player_achievements()
    fluffy = gen_player_achievements()
    jebb = gen_player_achievements()
    print(f"Player Steve: {steve}\n")
    print(f"Player Alex: {alex}\n")
    print(f"Player Fluffy: {fluffy}\n")
    print(f"Player Jebb: {jebb}\n")
    print("All distinct achievements:", steve.union(alex, jebb, fluffy))
    print()
    print("Common achievements", steve.intersection(alex, jebb, fluffy))
    print()
    print("Only Steve has:", steve.difference(alex, fluffy, jebb))
    print()
    print("Only Alex has:", alex.difference(steve, fluffy, jebb))
    print()
    print("Only Fluffy has:", fluffy.difference(steve, alex, jebb))
    print()
    print("Only Jebb has:", jebb.difference(alex, fluffy, steve))
    print()
    set_of_succes = set(lst_of_succes)
    print("Steve is missing:", set_of_succes.difference(steve))
    print()
    print("Alex is missing:", set_of_succes.difference(alex))
    print()
    print("Fluffy is missing:", set_of_succes.difference(fluffy))
    print()
    print("Jebb is missing:", set_of_succes.difference(jebb))


if __name__ == "__main__":
    main()
