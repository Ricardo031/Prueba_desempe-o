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
            for id, details in inventory.items():
                writer.writerow(
                    [
                        details["name"].capitalize(),
                        id,
                        details["age"],
                        details["course"],
                        details["state"],
                    ]
                )
        print(f"\033[1;32mInventory saved successfully to {filename}\033[0m")
        print("-----------------------------------")
    except Exception as e:
        print(f"\033[1;31mError saving inventory to CSV: {e}\033[0m")
