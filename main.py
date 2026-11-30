
import os
from datetime import date

archivo = "expedientes.txt"

tipos = [
    "Matricula",
    "Constancia",
    "Certificado de estudios"
]


def validar(nombre, dni, asunto):
    if not nombre or not asunto:
        return False

    if len(dni) != 8 or not dni.isdigit():
        return False

    return True


def cargar():
    lista = []
    malas = []

    if os.path.exists(archivo):
        with open(archivo, "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()

                if not linea:
                    continue

                partes = linea.split("|")

                if len(partes) == 6:
                    codigo_valido = (
                        partes[0].startswith("EXP-")
                        and partes[0].split("-")[-1].isdigit()
                    )

                    if codigo_valido and validar(
                        partes[2], partes[3], partes[5]
                    ):
                        lista.append(partes)
                    else:
                        malas.append(linea)
                else:
                    malas.append(linea)

    if malas:
        with open(
            "expedientes_danados.txt", "a", encoding="utf-8"
        ) as g:
            for linea in malas:
                g.write(linea + "\n")

        print("Hay", len(malas), "lineas danadas.")
        print("Se guardaron en expedientes_danados.txt")

    return lista


def guardar(lista):
    with open(archivo, "w", encoding="utf-8") as f:
        for exp in lista:
            f.write("|".join(exp) + "\n")


def elegir_tipo():
    print("\n--- TIPOS DE TRAMITE ---")

    for i in range(len(tipos)):
        print(i + 1, "-", tipos[i])

    op = input("Tipo de tramite: ").strip()

    while not op.isdigit() or not (1 <= int(op) <= len(tipos)):
        op = input("Opcion no valida, elige otra vez: ").strip()

    return tipos[int(op) - 1]


def mostrar(exp):
    print("\n------------------------------")
    print("Codigo:", exp[0])
    print("Fecha:", exp[1])
    print("Nombre:", exp[2])
    print("DNI:", exp[3])
    print("Tipo:", exp[4])
    print("Asunto:", exp[5])
    print("------------------------------")


def registrar(lista):
    while True:
        nombre = input("Nombre: ").strip().replace("|", "-")
        dni = input("DNI: ").strip()
        tipo = elegir_tipo()
        asunto = input("Asunto: ").strip().replace("|", "-")

        if validar(nombre, dni, asunto):
            break

        print("\nDatos invalidos, intente de nuevo.\n")

    mayor = 0

    for exp in lista:
        try:
            numero_exp = int(exp[0].split("-")[-1])

            if numero_exp > mayor:
                mayor = numero_exp

        except ValueError:
            continue

    numero = mayor + 1

    codigo = (
        "EXP-" + str(date.today().year) + "-"
        + str(numero).zfill(4)
    )

    fecha = str(date.today())

    nuevo = [codigo, fecha, nombre, dni, tipo, asunto]

    lista.append(nuevo)
    guardar(lista)

    print("\nExpediente registrado correctamente:", codigo)


def buscar(lista):
    codigo = input("Codigo a buscar: ").strip().upper()
    encontrado = False

    for exp in lista:
        if exp[0].upper() == codigo:
            mostrar(exp)
            encontrado = True
            break

    if not encontrado:
        print("Expediente no encontrado.")


def ordenar(lista):
    print("\n--- ORDENAR EXPEDIENTES ---")
    print("1. Por fecha")
    print("2. Por nombre")

    op = input("Opcion: ").strip()

    if op == "1":
        pos = 1
    elif op == "2":
        pos = 2
    else:
        print("Opcion no valida.")
        return

    lista.sort(key=lambda exp: exp[pos].lower())
    guardar(lista)

    print("\nExpedientes ordenados correctamente.")
    listar(lista)


def listar(lista):
    if len(lista) == 0:
        print("\nNo hay expedientes registrados.")
        return

    print("\n--- LISTA DE EXPEDIENTES ---")

    for exp in lista:
        mostrar(exp)

    print("Total de expedientes:", len(lista))


def menu():
    lista = cargar()
    opcion = ""

    while opcion != "5":
        print("\n========== MESA DE PARTES ==========")
        print("1. Registrar expediente")
        print("2. Buscar expediente")
        print("3. Ordenar expedientes")
        print("4. Listar expedientes")
        print("5. Salir")
        print("====================================")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            registrar(lista)

        elif opcion == "2":
            buscar(lista)

        elif opcion == "3":
            ordenar(lista)

        elif opcion == "4":
            listar(lista)

        elif opcion == "5":
            guardar(lista)
            print("\nHasta luego. Gracias por utilizar el sistema.")

        else:
            print("\nOpcion no valida. Intente nuevamente.")


if __name__ == "__main__":
    menu()
