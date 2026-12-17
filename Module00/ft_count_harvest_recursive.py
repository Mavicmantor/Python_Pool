def ft_count_harvest_recursive() -> None:
    max_day = int(input("Days until harvest: "))
    day = 1
    def ft_recurive_count(day: int) -> None:
        if day > max_day:
            return
        print(f"Day {day}")
        day += 1
        ft_recurive_count(day)
    ft_recurive_count(day)
    print("Harvest time!")

