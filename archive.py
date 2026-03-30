import csv


def save_csv(inventory, filename="store.csv"):
    """
    Guarda el inventario en un archivo CSV con el formato requerido.

    #?Args:
        inventory (dict): Inventario a guardar.
        filename (str, optional): Nombre del archivo. Defaults to "store.csv".
    """
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            # Encabezado en español según requerimiento de carga
            writer.writerow(["id", "name", "age", "course", "state"])
            for name, details in inventory.items():
                writer.writerow(
                    [
                        details["id"],
                        name.capitalize(),
                        details["age"],
                        details["course"],
                        details["state"],
                    ]
                )
        print(f"\033[1;32mInventory saved successfully to {filename}\033[0m")
        print("-----------------------------------")
    except Exception as e:
        print(f"\033[1;31mError saving inventory to CSV: {e}\033[0m")


def load_csv(filename="store.csv"):
    """
    Carga el inventario desde un archivo CSV.

    #?Args:
        filename (str, optional): Nombre del archivo. Defaults to "store.csv".

    Returns:
        dict: Inventario cargado.
    """
    inventory = {}
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = row["name"]
                inventory[name] = {
                    "id": int(row["id"]),
                    "age": int(row["age"]),
                    "course": int(row["course"]),
                    "state": row["state"],
                }
        print(f"\033[1;32mInventory loaded successfully from {filename}\033[0m")
        print("-----------------------------------")
    except FileNotFoundError:
        print(f"\033[1;34mNo existing inventory file found. Starting fresh.\033[0m")
    except Exception as e:
        print(f"\033[1;31mError loading inventory from CSV: {e}\033[0m")
    return inventory
