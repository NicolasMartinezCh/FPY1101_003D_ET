planes = {
    "F001": ["Plan Basico", "mensual", 1, False, False, "Libre"],
    "F002": ["Plan Premium", "trimestral", 3, True, True, "Completo"],
    "F003": ["Plan Anual", "anual", 12, True, True, "Libre"]
}

inscripciones = {
    "F001": [20000, 15],
    "F002": [50000, 10],
    "F003": [120000, 5]
}

def validar_entero(msg):
    while True:
        try:
            n = int(input(msg))
            if n > 0:
                return n
            else:
                print("Debe ingresar un numero mayor que 0")
        except:
            print("Debe ingresar valores enteros")

def validar_texto(msg):
    while True:

        texto = input(msg)
        if texto.strip() != "":
            return texto
        else:
            print("No puede estar vacio")

def validar_tipo():
    while True:
        tipo = input("Ingrese tipo (mensual/trimestral/anual): ").lower()
        if tipo in ["mensual","trimestral","anual"]:
            return tipo
        print("Tipo invalido")

def validar_sn(msg):
    while True:
        op = input(msg).lower()
        if op == "s":
            return True
        
        elif op == "n":
            return False
        print("ingrese si o no")

def buscar_codigo(codigo):
    return codigo.upper() in planes

def cupos_tipo(tipo):
    total = 0
    for codigo,datos in planes.items():
        if datos[1].lower() == tipo.lower():

            print(codigo,datos[0],inscripciones[codigo][1])
            total += inscripciones[codigo][1]

    print("Total de cupos: ",total)

def eliminar_plan(codigo):
    codigo=codigo.upper()
    if buscar_codigo(codigo):
        del planes[codigo]
        del inscripciones[codigo]
        return True
    return False
def busqueda_precio(p_min,p_max):

    lista = []

    for codigo,datos in inscripciones.items():
        if datos[0] >= p_min and datos[0] <= p_max and datos[1] > 0:
            lista.append(planes[codigo][0]+"-"+codigo)

    if len(lista)==0:
        print("No hay planes en ese rango de precios!")
    else:
        lista.sort()
        for i in lista:
            print(i)

def agregar_plan(codigo,nombre,tipo,duracion,piscina,clases,horario,precio,cupos):
    codigo = codigo.upper()

    if buscar_codigo(codigo):
        return False

    planes[codigo]=[nombre,tipo,duracion,piscina,clases,horario]

    inscripciones[codigo]=[precio,cupos]

    return True

def actualizar_precio(codigo,nuevo_precio):
    codigo = codigo.upper()
    if buscar_codigo(codigo):
        inscripciones[codigo][0]=nuevo_precio
        return True
    return False
while True:

    print("\n====== MENU PRINCIPAL ======")
    print("[1] - Cupos por tipo de plan")
    print("[2] - Busqueda de planes por rango de precio")
    print("[3] - Actualizar precio del plan")
    print("[4] - Agregar plan")
    print("[5] - Eliminar plan")
    print("[6] - Salir")
    print("===============================")

    opcion = validar_entero("Ingrese una opcion: ")

    if opcion == 1:
        tipo = validar_tipo()
        cupos_tipo(tipo)

    elif opcion == 2:
        minimo = validar_entero("Ingrese precio minimo: ")
        while True:
            maximo = validar_entero("Ingrese precio maximo: ")
            if maximo >= minimo:
                break
            print("El precio maximo no puede ser menor")
        print("Los planes encontrados son: ")
        busqueda_precio(minimo,maximo)

    elif opcion == 3:
            while True:
                codigo = validar_texto("Ingrese código del plan: ").upper()

                if buscar_codigo(codigo):
                    precio = validar_entero("Ingrese nuevo precio: ")
                    actualizar_precio(codigo,precio)
                    print("Precio actualizado")
                else:
                    print("El Codigo no existe!")

                seguir = input("¿Desea actualizar otro precio? (s/n): ").lower()
                if seguir != "s":
                    break

    elif opcion == 4:

        while True:
            codigo = validar_texto("Ingrese codigo: ").upper()
            if buscar_codigo(codigo):
                print("El codigo ya existe")
            else:
                break

        nombre = validar_texto("Ingrese nombre del plan: ")
        tipo = validar_tipo()

        if tipo == "mensual":
            duracion = 1
        elif tipo == "trimestral":
            duracion = 3
        else:
            duracion = 12

        piscina = validar_sn("¿Incluye piscina? (s/n): ")
        clases = validar_sn("¿Incluye clases? (s/n): ")
        horario = validar_texto("Ingrese horario: ")
        precio = validar_entero("Ingrese precio mensual: ")
        cupos = validar_entero("Ingrese cupos: ")

        if agregar_plan(codigo,nombre,tipo,duracion,piscina,clases,horario,precio,cupos):
            print("Plan agregado")
        else:
            print("No se pudo agregar")

    elif opcion == 5:

        codigo = validar_texto("Ingrese codigo: ").upper()

        if buscar_codigo(codigo):
            confirmar = input("¿Seguro que desea eliminar? (s/n): ").lower()

            if confirmar == "s":
                eliminar_plan(codigo)
                print("Plan eliminado")
            else:
                print("Operacion cancelada")
        else:
            print("Codigo no encontrado")

    elif opcion == 6:
        print("Programa finalizado")
        break

    else:
        print("Opcion invalida")