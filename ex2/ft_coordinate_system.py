import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        user_input = input(
            "Enter new coordinates as floats in format 'x,y,z': "
            )
        coordinates_list = user_input.split(",")
        try:
            x, y, z = coordinates_list
        except ValueError:
            print("Invalid syntax")
            continue
        valid_coord = []
        error = False
        for coordinate in coordinates_list:
            try:
                valid_coord.append(float(coordinate))
            except ValueError:
                print(
                    f"Error on parameter: '{coordinate.strip()}'"
                    f"could not convert string to float: "
                    f"'{coordinate.strip()}'"
                    )
                error = True
                break
        if not error:
            return (
                valid_coord[0], valid_coord[1], valid_coord[2]
                )


def distance_to_center(pos: tuple[float, float, float]) -> float:
    x, y, z = pos
    return math.sqrt(x**2 + y**2 + z**2)


def distance_in_between(
        pos1: tuple[float, float, float],
        pos2: tuple[float, float, float]
        ) -> float:
    x1, y1, z1 = pos1
    x2, y2, z2 = pos2
    return (math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2))


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
    print(f"Distance to center: {distance_to_center(pos1):.4f}")
    print()
    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    print(f"Distance in between the 2 sets of coordinates: "
          f"{distance_in_between(pos1, pos2):.4f}"
          )
