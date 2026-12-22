import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        input1 = input("Enter new coordinates as float in format 'x,y,z': ")
        try:
            x, y, z = input1.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        try:
            fx = float(x)
        except ValueError as e:
            print(f"Error on parameter '{x}': {e}")
            continue
        try:
            fy = float(y)
        except ValueError as e:
            print(f"Error on parameter '{y}': {e}")
            continue
        try:
            fz = float(z)
        except ValueError as e:
            print(f"Error on parameter '{z}': {e}")
            continue
        return (fx, fy, fz)


def main() -> None:
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    p1 = get_player_pos()
    print(f"Got a first tuple: {p1}")
    print(f"It includes: X={p1[0]}, Y={p1[1]}, Z={p1[2]}")
    dtc = round(math.sqrt((p1[0])**2 + (p1[1])**2 + (p1[2])**2), 4)
    print(f"Distance to center: {dtc}")
    print()
    print("Get a second set of coordinates")
    p2 = get_player_pos()
    d = math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2 + (p1[2] - p2[2])**2)
    print(f"Distance between the 2 sets of coordinates: {round(d, 4)}")


if __name__ == "__main__":
    main()
