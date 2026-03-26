coders = {
    1: {
        "id": 1048229292,
        "nombre": "Jander",
        "apellido": "Argueilo",
        "edad": 30,
        "nvlIngles": "A0"
    },
    2: {
        "id": 1048229296,
        "nombre": "Luisa",
        "apellido": "De la Rosa",
        "edad": 19,
        "nvlIngles": "C30"
    },
    3: {
        "id": 1048229297,
        "nombre": "Maria",
        "apellido": "Sanchez",
        "edad": 19,
        "nvlIngles": "C1"
    }
}


class GestorCoders:
    def __init__(self, coders_iniciales=None):
        self.coders = coders_iniciales if coders_iniciales else {}

    def añadir_coder(self, id_coder, nombre, apellido, edad, nvlIngles, id_key=None):
        if id_key is None:
            id_key = max(self.coders.keys()) + 1 if self.coders else 1

        self.coders[id_key] = {
            "id": id_coder,
            "nombre": nombre,
            "apellido": apellido,
            "edad": edad,
            "nvlIngles": nvlIngles
        }

        print(f" Coder '{nombre}' añadido con ID {id_key}.")

    def actualizar_coder(self, id_key, kwargs):
        if id_key not in self.coders:
            print(f" No existe un coder con ID {id_key}.")
            return

        for campo, valor in kwargs.items():
            if campo in self.coders[id_key]:
                self.coders[id_key][campo] = valor
            else:
                print(f" Campo '{campo}' no valido.")

        print(f" Coder actualizado.")

    def eliminar_coder(self, id_key):
        if id_key in self.coders:
            eliminado = self.coders.pop(id_key)
            print(f" Coder '{eliminado['nombre']}' eliminado.")
        else:
            print(f"No existe ese ID.")

    def buscar_coder(self, id_key):
        if id_key in self.coders:
            print(self.coders[id_key])
        else:
            print("No encontrado")

    def mostrar_todos(self):
        for id_key, datos in self.coders.items():
            print(f"\nID: {id_key}")
            for k, v in datos.items():
                print(f"{k}: {v}")



gestor = GestorCoders(coders)

def menu():
    continuar = "si"
    while continuar .lower() == "si":
        print("\n===== MENU =====")
        print("1. Añadir")
        print("2. Actualizar")
        print("3. Eliminar")
        print("4. Buscar")
        print("5. Mostrar todos")
        print("6. Salir")

        op = input("Opcion: ")

        if op == "1":
            gestor.añadir_coder(
                int(input("ID: ")),
                input("Nombre: "),
                input("Apellido: "),
                int(input("Edad: ")),
                input("Nivel inglés: ")
            )

        elif op == "2":
            id_key = int(input("ID a actualizar: "))
            campo = input("Campo: ")
            valor = input("Nuevo valor: ")

            if campo == "edad":
                valor = int(valor)

            gestor.actualizar_coder(id_key, {campo: valor})

        elif op == "3":
            gestor.eliminar_coder(int(input("ID a eliminar: ")))

        elif op == "4":
            gestor.buscar_coder(int(input("ID: ")))

        elif op == "5":
            gestor.mostrar_todos()

        elif op == "6":
            break

        else:
            print(" Opcion invalida")
            
    continuar = input("Quieres continuar: (si/no)")


menu()
