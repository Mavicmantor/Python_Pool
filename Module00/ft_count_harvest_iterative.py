def ft_count_harvest_iterative() -> None:
    max_day = int(input("Days until harvest: "))
    day = 1
    while max_day >= day:
        print(f"Day {day}")
        day += 1
    print("Harvest time!")
