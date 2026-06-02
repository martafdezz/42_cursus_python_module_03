import sys


def show_data(av: list[str]) -> None:
    print(f"Program name: {av[0]}")
    if len(av) <= 1:
        print("No arguments provided!")
    else:
        for num in range(1, len(av)):
            print(f"Argument {num}: {av[num]}")
    print(f"Total arguments: {len(av)}")


if __name__ == "__main__":
    print("=== Command Quest ===")
    show_data(sys.argv)
