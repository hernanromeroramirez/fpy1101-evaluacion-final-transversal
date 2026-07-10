planes = {
    "F001": ["Plan Básico", "mensual", 1, False, False, "libre"],
    "F002": ["Plan Full", "mensual", 1, True, True, "libre"],
    "F003": ["Plan Estudiante", "trimestral", 3, False, True, "tarde"],
    "F004": ["Plan Senior", "trimestral", 3, True, False, "mañana"],
    "F005": ["Plan Anual Pro", "anual", 12, True, True, "libre"],
    "F006": ["Plan Nocturno", "mensual", 1, False, True, "noche"]
}

inscripciones = {
    "F001": [14990, 30],
    "F002": [22990, 10],
    "F003": [39990, 0],
    "F004": [35990, 6],
    "F005": [159990, 2],
    "F006": [18990, 15]
}

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))

            if 1 <= opcion <= 6:
                return opcion

            print("Debe seleccionar una opción válida")

        except ValueError:
            print("Debe seleccionar una opción válida")

def validar_codigo(codigo):
    return codigo.strip() != ""

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_tipo(tipo):
    return tipo.lower() in ["mensual", "trimestral", "anual"]

def validar_duracion(duracion):
    return duracion > 0

def validar_piscina(acceso_piscina):
    return acceso_piscina.lower() in ["s", "n"]

def validar_clases(incluye_clases):
    return incluye_clases.lower() in ["s", "n"]

def validar_horario(horario):
    return horario.strip() != ""

def validar_precio(precio):
    return precio > 0

def validar_cupos(cupos):
    return cupos >= 0

def buscar_codigo(codigo, inscripciones):
    codigo = codigo.upper()

    for cod in inscripciones:
        if cod.upper() == codigo:
            return True

    return False

def cupos_tipo(tipo, planes, inscripciones):
    total = 0

    for codigo in planes:
        if planes[codigo][1].lower() == tipo.lower():
            total += inscripciones[codigo][1]

    print(f"El total de cupos disponibles es: {total}")

def busqueda_precio(p_min, p_max, planes, inscripciones):
    encontrados = []

    for codigo in inscripciones:
        precio = inscripciones[codigo][0]
        cupos = inscripciones[codigo][1]

        if precio >= p_min and precio <= p_max and cupos > 0:
            nombre = planes[codigo][0]
            encontrados.append(f"{nombre}--{codigo}")

    if len(encontrados) == 0:
        print("No hay planes en ese rango de precios.")
    else:
        encontrados.sort()
        print("Los planes encontrados son:", encontrados)

def actualizar_precio(codigo, nuevo_precio, inscripciones):
    codigo = codigo.upper()

    if buscar_codigo(codigo, inscripciones):
        inscripciones[codigo][0] = nuevo_precio
        return True
    else:
        return False

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases,
                 horario, precio, cupos, planes, inscripciones):

    codigo = codigo.upper()

    if buscar_codigo(codigo, inscripciones):
        return False

    planes[codigo] = [
        nombre,
        tipo.lower(),
        duracion,
        acceso_piscina,
        incluye_clases,
        horario
    ]

    inscripciones[codigo] = [
        precio,
        cupos
    ]

    return True

def eliminar_plan(codigo, planes, inscripciones):
    codigo = codigo.upper()

    if buscar_codigo(codigo, inscripciones):
        del planes[codigo]
        del inscripciones[codigo]
        return True

    return False

while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        tipo = input("Ingrese tipo de plan a consultar: ")
        cupos_tipo(tipo, planes, inscripciones)

    elif opcion == 2:

        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))

                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break

                print("Debe ingresar valores válidos")

            except ValueError:
                print("Debe ingresar valores enteros")

        busqueda_precio(p_min, p_max, planes, inscripciones)

    elif opcion == 3:

        continuar = "s"

        while continuar == "s":

            codigo = input("Ingrese código del plan: ")

            while True:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))

                    if nuevo_precio > 0:
                        break

                    print("Precio inválido")

                except ValueError:
                    print("Debe ingresar un número entero")

            if actualizar_precio(codigo, nuevo_precio, inscripciones):
                print("Precio actualizado")
            else:
                print("El código no existe")

            while True:
                continuar = input("¿Desea actualizar otro precio (s/n)?: ").lower()

                if continuar in ["s", "n"]:
                    break

                print("Debe ingresar s o n")

    elif opcion == 4:

        codigo = input("Ingrese código del plan: ")
        nombre = input("Ingrese nombre del plan: ")
        tipo = input("Ingrese tipo (mensual/trimestral/anual): ")

        try:
            duracion = int(input("Ingrese duración (meses): "))
            precio = int(input("Ingrese precio: "))
            cupos = int(input("Ingrese cupos: "))
        except ValueError:
            print("Debe ingresar valores enteros.")
            continue

        acceso = input("¿Incluye acceso a piscina? (s/n): ")
        clases = input("¿Incluye clases grupales? (s/n): ")
        horario = input("Ingrese horario: ")

        if not validar_codigo(codigo):
            print("Código inválido")

        elif not validar_nombre(nombre):
            print("Nombre inválido")

        elif not validar_tipo(tipo):
            print("Tipo inválido")

        elif not validar_duracion(duracion):
            print("Duración inválida")

        elif not validar_piscina(acceso):
            print("Valor inválido para piscina")

        elif not validar_clases(clases):
            print("Valor inválido para clases")

        elif not validar_horario(horario):
            print("Horario inválido")

        elif not validar_precio(precio):
            print("Precio inválido")

        elif not validar_cupos(cupos):
            print("Cupos inválidos")

        else:

            acceso = acceso.lower() == "s"
            clases = clases.lower() == "s"

            if agregar_plan(
                codigo,
                nombre,
                tipo.lower(),
                duracion,
                acceso,
                clases,
                horario,
                precio,
                cupos,
                planes,
                inscripciones,
            ):
                print("Plan agregado")
            else:
                print("El código ya existe")

    elif opcion == 5:

        codigo = input("Ingrese código del plan: ")

        if eliminar_plan(codigo, planes, inscripciones):
            print("Plan eliminado")
        else:
            print("El código no existe")

    elif opcion == 6:
        print("Programa finalizado.")
        break
