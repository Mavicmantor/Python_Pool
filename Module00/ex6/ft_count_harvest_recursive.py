def ft_count_harvest_recursive() -> None:
    max_day = int(input("Days until harvest: "))
    day = 1

    def ft_recursive_count(day: int) -> None:
        if day > max_day:
            return
        print(f"Day {day}")
        day += 1
        ft_recursive_count(day)
    ft_recursive_count(day)
    print("Harvest time!")
