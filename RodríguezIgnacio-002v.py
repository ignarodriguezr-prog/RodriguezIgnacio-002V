#PetMarket--
#-Ignacio Rodríguez - 001v
def mostrar_menu():
    print("""
        -----------MENU PRINCIPAL----------
        1.- Unidades por categoría
        2.- Busqueda por rango de precio
        3.- Agregar producto
        4.- Actualizar precio
        5.- Eliminar producto
        6.- Salir
        """)
    
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese la opcion: "))

            if opcion >= 1 and opcion <= 6:
                return opcion

            print("Opcion invalida, ingrese un numero entre (1 y 6)")
        except ValueError:
            print("Opcion invalida, ingrese un numero entre (1 y 6)")

def validar_texto(texto):
    return texto.strip() != ""

def validar_decimal_positivo(valor):
    try:
        valor_decimal = float(valor)
        return valor_decimal > 0
    except ValueError:
        return False

def validar_entero_positivo(valor):
    try:
        valor_entero = int(valor)
        return valor_entero > 0
    except ValueError:
        return False
    
def validar_entero_no_negativo(valor):
    try:
        valor_entero = int(valor)
        return valor_entero >= 0
    except ValueError:
        return False
    
def validar_si_no(valor):
    valor = valor.strip().lower()
    return valor == "si" or valor == "no"

def convertir_si_no_a_booleano(valor):
    valor = valor.strip().lower()
    if valor == "si":
        return True
    elif valor == "no":
        return False
    
def buscar_codigo(productos, codigo):
    codigo = codigo.strip().upper()
    for clave in productos:
        if clave.upper() == codigo:
            return True
    return False

def validar_codigo_nuevo(productos, codigo):
    codigo = codigo.strip().upper()
    if buscar_codigo(productos, codigo):
        return False
    return True

def unidades_por_categoria(productos, stock, categoria):
    total = 0
    categoria = categoria.strip().lower()
    for codigo in productos:
        categoria_producto = productos[codigo][1].strip().lower()
        if categoria_producto == categoria:
            total += stock[codigo][1]
    print(f"Total de unidades en la categoría {categoria}: {total}")

def busqueda_por_rango_precio(productos, stock, precio_min, precio_max):
    encontrados = []
    for codigo in stock:
        precio = stock[codigo][0]
        unidades = stock[codigo][1]
        if precio >= precio_min and precio <= precio_max:
            nombre = productos[codigo][0]
            encontrados.append(f"Código: {codigo}, Nombre: {nombre}, Precio: {precio}, Unidades: {unidades}")
    encontrados.sort()

    if len(encontrados) == 0:
        print("No se encontraron productos en el rango de precio especificado.")
    else:
        print("Productos encontrados:")
        for producto in encontrados:
            print(producto)

def pedir_rango_precios():
    while True:
        try:
            p_min = float(input("Ingrese el precio mínimo: "))
            p_max = float(input("Ingrese el precio máximo: "))
            if p_min < 0 or p_max < 0:
                print("Los precios deben ser positivos.")
            elif p_min > p_max:
                print("El precio mínimo no puede ser mayor que el precio máximo.")
            else:
                return p_min, p_max
        except ValueError:
            print("Por favor, ingrese valores numéricos válidos para los precios.")

def agregar_producto(productos, stock):
    codigo = input("Ingrese el código del producto: ").strip().upper()
    while not validar_codigo_nuevo(productos, codigo):
        print("El código ya existe. Ingrese un código único.")
        codigo = input("Ingrese el código del producto: ").strip().upper()
    nombre = input("Ingrese el nombre del producto: ").strip()
    while not validar_texto(nombre):
        print("El nombre no puede estar vacío.")
        nombre = input("Ingrese el nombre del producto: ").strip()
    categoria = input("Ingrese la categoría del producto: ").strip()
    while not validar_texto(categoria):
        print("La categoría no puede estar vacía.")
        categoria = input("Ingrese la categoría del producto: ").strip()
    marca = input("Ingrese la marca del producto: ").strip()
    while not validar_texto(marca):
        print("La marca no puede estar vacía.")
        marca = input("Ingrese la marca del producto: ").strip()
    precio_input = input("Ingrese el precio del producto: ").strip()
    while not validar_entero_positivo(precio_input):
        print("El precio debe ser un número positivo.")
        precio_input = input("Ingrese el precio del producto: ").strip()
    peso_input = input("Ingrese el peso del producto: ").strip()
    while not validar_decimal_positivo(peso_input):
        print("El peso debe ser un número decimal positivo.")
        peso_input = input("Ingrese el peso del producto: ").strip()
    unidades_input = input("Ingrese la cantidad de unidades en stock: ").strip()
    while not validar_entero_positivo(unidades_input):
        print("La cantidad de unidades debe ser un número entero positivo.")
        unidades_input = input("Ingrese la cantidad de unidades en stock: ").strip()
    importado_input = input("¿El producto es importado? (si/no): ").strip().lower()
    while not validar_si_no(importado_input):
        print("Por favor, ingrese 'si' o 'no' para indicar si el producto es importado.")
        importado_input = input("¿El producto es importado? (si/no): ").strip().lower()
    
    peso = float(peso_input)
    precio = int(precio_input)
    unidades = int(unidades_input)
    es_importado = convertir_si_no_a_booleano(importado_input)

    codigo = codigo.strip().upper()

    if buscar_codigo(productos, codigo):
        print(f"El código {codigo} ya existe. No se puede agregar el producto.")
        return
    
    productos[codigo] = [nombre, categoria, marca, peso, es_importado]
    stock[codigo] = [precio, unidades]
    print(f"Producto {nombre} agregado exitosamente con código {codigo}.")

def actualizar_precio(productos, stock):
    codigo = input("Ingrese el código del producto a actualizar: ").strip().upper()
    if not buscar_codigo(productos, codigo):
        print(f"El código {codigo} no existe. No se puede actualizar el precio.")
        return

    precio_input = input("Ingrese el nuevo precio del producto: ").strip()
    while not validar_entero_positivo(precio_input):
        print("El precio debe ser un número positivo.")
        precio_input = input("Ingrese el nuevo precio del producto: ").strip()

    precio = int(precio_input)
    stock[codigo][0] = precio
    print(f"Precio del producto con código {codigo} actualizado a {precio}.")

    
def eliminar_producto(productos, stock):
        codigo = input("Ingrese el código del producto a eliminar: ").strip().upper()
        if not buscar_codigo(productos, codigo):
            print(f"El código {codigo} no existe. No se puede eliminar el producto.")
            return

        del productos[codigo]
        del stock[codigo]
        print(f"Producto con código {codigo} eliminado exitosamente.")

def main():
    productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
    } 

    stock = {
        "M001": [32990, 12],
        'M002': [9990, 0],
        'M003': [5490, 25],
        'M004': [7990, 5],
        'M005': [11990, 7],
        'M006': [24990, 3],
    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            categoria = input("Ingrese la categoría a consultar: ")
            unidades_por_categoria(productos, stock, categoria)
        elif opcion == 2:
            precio_min, precio_max = pedir_rango_precios()
            busqueda_por_rango_precio(productos, stock, precio_min, precio_max)
        elif opcion == 3:
            agregar_producto(productos, stock)
        elif opcion == 4:
            actualizar_precio(productos, stock)
        elif opcion == 5:
            eliminar_producto(productos, stock)
        elif opcion == 6:
            print("Saliendo del programa...")
            break
main()