import sys


def main() -> None:
    args: list[str] = sys.argv[1:]
    inventory: dict[str, int] = {}
    print("=== Inventory System Analysis ===")
    for arg in args:
        if ":" not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue
        item: str
        quantity_str: str
        item, quantity_str = arg.split(':')
        if item in inventory:
            print(f"Redundant item '{arg}' - discarding")
            continue
        try:
            quantity = int(quantity_str)
        except Exception as e:
            print(f"Quantity error for '{item}': {e}")
            continue
        inventory[item] = quantity
    print(f"Got inventory: {inventory}")
    items: list[str] = list(inventory.keys())
    print(f"Item list: {items}")
    total: int = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total}")
    for item in inventory:
        percentage: float = inventory[item] / total * 100
        print(f"Item {item} represents {round(percentage, 1)}%")
    max_item = items[0]
    min_item = items[0]
    for item in items:
        if max_item is None or inventory[item] > inventory[max_item]:
            max_item = item
        if min_item is None or inventory[item] < inventory[min_item]:
            min_item = item
    print(
        f"Item most abundant: {max_item} with quantity "
        f"{inventory[max_item]}"
        )
    print(
        f"Item less abundant: {min_item} with quantity "
        f"{inventory[min_item]}"
        )
    inventory.update({"magic item": 1})
    print(f"Updated inventory: {inventory}")


main()
