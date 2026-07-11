# ==========================
# PETMARKET
# ==========================

productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
}

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3]
}

def leer_opcion():
    while True: 
        try:
            opcion = int(input("Ingrese la opción que desee: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("debe seleccionar una opción valida")
        except:
            print("debe seleccionar una opción valida")


def unidades_categoria(categoria, productos, stock):
    total=0

    for codigo in productos:
        if productos[codigo][1].lower() == categoria.lower():
            total+= stock[codigo][1]

    print("El total de unidades disponibles es:", total)

def busqueda_precio(p_min, p_max, productos, stock):
    lista = []
    for codigo in stock:

        precio = stock[codigo][0]
        unidades = stock[codigo][1]

        if precio >= p_min and precio <= p_max and unidades > 0:
            nombre = productos[codigo][0]
            lista.append(nombre + "--" + codigo)

    lista.sort()

    if len(lista) == 0:
        print("No hay productos en ese rango de precios")
    else:
        print("Los productos encontrados son:", lista)

def buscar_codigo(codigo, stock):
    codigo = codigo.upper()

    for c in stock:
        if c.upper() == codigo:
            return True
        
    return False


def actualizar_precio(codigo, nuevo_precio, stock):                         
    codigo = codigo.upper()

    if buscar_codigo(codigo, stock):
        stock[codigo][0] = nuevo_precio
        return True
    
    return False


def validar_codigo(codigo, productos):
    if codigo.strip() == "":
        return False
    
    if codigo.upper() in productos:
        return False
    
    return True

def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_categoria(categoria):
    return categoria.strip() != ""


def validar_marca(marca):
    return marca.strip() != ""


def validar_peso(peso):
    return peso > 0


def validar_importado(valor):
    return valor.lower() == "s" or valor.lower() == "n"


def validar_cachorro(valor):
    return valor.lower() == "s" or valor.lower() == "n"


def validar_precio(precio):
    return precio > 0


def validar_unidades(unidades):
    return unidades >= 0


def agregar_producto(codigo, nombre, categoria, marca, peso, importado, cachorro, precio, unidades, productos, stock):

    if codigo.upper() in productos:
        return False
    
    productos[codigo.upper()] = [nombre, categoria, marca, peso, importado, cachorro]
    
    stock[codigo.upper()] = [precio, 
unidades]
    return True


def eliminar_producto(codigo, productos, stock):

    codigo = codigo.upper()

    if buscar_codigo(codigo, stock):

        del productos[codigo]
        del stock[codigo]

        return True
    
    return False

while True:

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")

    opcion = leer_opcion()

    if opcion == 1:

        categoria = input("ingrese categoria a consultar: ")
        
        unidades_categoria(categoria, productos, stock)

    elif opcion == 2:

        while True:

            try:
                minimo = int(input("Ingrese precio mínimo: "))
                maximo = int(input("Ingrese precio máximo: "))

                if minimo >= 0 and maximo >= 0 and minimo <= maximo:
                    break

            except:
                print("debe ingresar valores enteros")

        busqueda_precio(minimo, maximo, productos, stock)

    elif opcion == 3:

        while True: 
            
            codigo = input("ingrese el codigo del producto: ").upper()

            while True:
                
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))

                    if nuevo_precio > 0:
                        break
                
                except:
                    pass
            
            if actualizar_precio(codigo, nuevo_precio, stock):
                print("precio actualizado correctamente")
            else:
                print("el codigo no existe")
            
            seguir = input("Desea actualizar otro precio (s/n)?: ").lower()

            if seguir == "n":
                break
        
    elif opcion == 4:

        codigo = input("ingrese codigo").upper()
        nombre = input("ingrese nombre")
        categoria = input("ingrese categoria")
        marca = input(" ingrese marca: ")

        try:
            peso = float(input("ingrese peso (kg): "))
        except:
            peso = -1

        importado=input("es importado? (s/n): ").lower()
        cachorro = input("es para cachorro (s/n)").lower()

        try:
            precio = int(input("ingrese precio: "))
        except:
            precio = -1
        
        try: 
            unidades = int(input("ingrese unidades: "))
        except:
            unidades = -1
        
        if not validar_codigo(codigo, productos):
            print("codigo invalido")
        
        elif not validar_nombre(nombre):
            print("categoria invalida")
        
        elif not validar_categoria(categoria):
            print("Categoría inválida")

        elif not validar_marca(marca):
            print("Marca inválida")

        elif not validar_peso(peso):
            print("Peso inválido")

        elif not validar_importado(importado):
            print("Importado inválido")

        elif not validar_cachorro(cachorro):
            print("Dato cachorro inválido")

        elif not validar_precio(precio):
            print("Precio inválido")

        elif not validar_unidades(unidades):
            print("Unidades inválidas")

        else:

            importado = importado == "s"
            cachorro = cachorro == "s"

            if agregar_producto(codigo, nombre, categoria, marca, peso, importado, cachorro, precio, unidades, productos, stock):
                print("producto agregado")
            else:
                print("el codigo ya existe")
    
    elif opcion == 5:
        
        codigo = input("ingrese codigo del producto: ").upper()

        if eliminar_producto(codigo, productos, stock):
            print("producto eliminado")
        else:
            print("el codigo no existe")
        
    elif opcion == 6:

        print("programa finalizado.")
        break



