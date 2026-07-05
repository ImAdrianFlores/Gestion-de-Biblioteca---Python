import os
import time
                                    # Importo librerias de tiempo y del sistema para limpiar la terminal
libros = []
socios = []
prestamos = []

def limpiar():                      # Limpia la terminal
    os.system('cls')

def mostrar_menu():                 # Muestra el menú principal
    limpiar()
    time.sleep(0.3)
    print("╔═══════════════════════════════════╗")
    print("║            BIBLIOTECA             ║")
    print("╠═══════════════════════════════════╝")
    mostrarMenuLista = ["Gestion de Libros", "Gestion de Socios","Gestion de Prestamos", "Reportes y estadisticas", "Salir"]
    for i, opcion in enumerate(mostrarMenuLista):
        print(f"║[{i+1}] ► {opcion}")
        time.sleep(0.1)

def agregar_libro():                # Agrega un nuevo libro a la biblioteca
    limpiar()
    print("╔═══════════════════════════════════╗")
    print("║        Agregar Nuevo Libro        ║")
    print("╠═══════════════════════════════════╝")

    while True:                     # Validacion de ISBN (debe ser unico)
        isbn = input("ISBN (13 dígitos): ")
        if len(isbn) == 13 and isbn.isdigit():  # Verificar si el ISBN ya existe
            existe = False
            for libro in libros:
                if libro["isbn"] == isbn:
                    existe = True
                    break
            if not existe:
                break
            else:
                print("[Error: Ya existe un libro con este ISBN]")
        else:
            print("[Error: El ISBN debe tener exactamente 13 digitos numericos]")

    while True:                      # Validacion de titulo (no vacio)
        titulo = input("Titulo: ").strip()
        if titulo:
            break
        else:
            print("[Error: El título no puede estar vacio]")
    
    
    while True:                     # Validacion de autor (no vacio)
        autor = input("Autor: ").strip()
        if autor:
            break
        else:
            print("[Error: El autor no puede estar vacio]")

    while True:                     # Validacion de año de publicacion (numero positivo)
        try:
            anio = int(input("Año de publicacion: "))
            if anio > 0:
                break
            else:
                print("[Error: El año debe ser un numero positivo]")
        except ValueError:
            print("[Error: Debe ingresar un numero valido]")
                                    # Validación de genero (seleccion de lista)
    generos = ["Novela", "Ciencia Ficcion", "Fantasia", "Terror", "Biografia", 
                "Historia", "Poesia", "Teatro", "Infantil", "Otro"]
    print("Géneros disponibles:", ", ".join(generos))
    while True:
        genero = input("Género: ").capitalize()
        if genero in generos:
            break
        else:
            print("[Error: Género no valido. Seleccione uno de la lista]")

    while True:                     # Validacion de ejemplares (numero positivo)
        try:
            ejemplares = int(input("Cantidad de ejemplares: "))
            if ejemplares > 0:
                break
            else:
                print("[Error: La cantidad debe ser un número positivo]")
        except ValueError:
            print("[Error: Debe ingresar un numero válido]")

    libro = {                       # Crear diccionario con los datos del libro
        "isbn": isbn,
        "titulo": titulo,
        "autor": autor,
        "anio": anio,
        "genero": genero,
        "ejemplares": ejemplares,
        "disponibles": ejemplares
    }
    
    libros.append(libro)
    print(f"\n[✔ - Libro '{titulo}' agregado exitosamente]")
    input("\n[ENTER] para regresar ↩ ")

def listar_libros():                # Muestra todos los libros en la biblioteca
    limpiar()
    print("╔═══════════════════════════════════╗")
    print("║        Listado de Libros          ║")
    print("╠═══════════════════════════════════╝")
    if not libros:
        print("No hay libros registrados.")
        input("\n[ENTER] para regresar ↩ ")
        return
    
    for i, libro in enumerate(libros, 1):
        print(f"║[{i}] {libro['titulo']} ({libro['autor']}) - {libro['anio']}")
        print(f"║    ISBN: {libro['isbn']}\n║    Género: {libro['genero']}")
        print(f"║    Ejemplares: {libro['ejemplares']}\n║    Disponibles: {libro['disponibles']}")
        print("╠════════════════════════════════════")
    input("\n[ENTER] para regresar ↩  ↩ ")

def buscar_libro():                 # Busca libros por título
    limpiar()
    print("╔═══════════════════════════════════╗")
    print("║            Buscar Libro           ║")
    print("╠═══════════════════════════════════╝")
    if not libros:
        print("No hay libros registrados.")
        return

    termino = input("║Ingrese termino de búsqueda (titulo o autor): ").lower()
    encontrados = []

    for libro in libros:
        if termino in libro["titulo"].lower() or termino in libro["autor"].lower():
            encontrados.append(libro)

    if encontrados:
        print(f"║\n║Se encontraron {len(encontrados)} libros:")
        for i, libro in enumerate(encontrados, 1):
            print(f"║{i}. {libro['titulo']} ({libro['autor']}) - {libro['anio']}")
        input("\n[ENTER] para regresar ↩ ")
    else:
        print("No se encontraron libros con ese término de búsqueda.")
        input("\n[ENTER] para regresar ↩  ↩ ")

def ordenar_libros_anio():          # Ordena los libros por año de publicación (más recientes primero)
    limpiar()
    if not libros:
        print("No hay libros registrados.")
        input("\n[ENTER] para regresar ↩  ↩ ")
        return

    n = len(libros)                 # Usamos el algoritmo de ordenamiento burbuja
    for i in range(n-1):
        for j in range(0, n-i-1):
            if libros[j]["anio"] < libros[j+1]["anio"]:
                libros[j], libros[j+1] = libros[j+1], libros[j]
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║Libros ordenados por año de publicación (más recientes primero)║")
    print("╠═══════════════════════════════════════════════════════════════╝")
    for i, libro in enumerate(libros, 1):
        print(f"║[{i}] ► {libro['titulo']} ({libro['autor']}) - {libro['anio']}")
    input("\n[ENTER] para regresar ↩  ↩ ")

def gestion_libros():               # Menu para la gestion de libros
    while True:
        limpiar()
        print("╔═══════════════════════════════════╗")
        print("║          Gestion De Libros        ║")
        print("╠═══════════════════════════════════╝")
        gestionLista = ["Agregar nuevo libro", "Listar todos los libros", "buscar libro por titulo", 
                        "Ordenar libros por año de publicacion","Volver al menu principal"]
        for i, opcion in enumerate(gestionLista):
            print(f"║[{i+1}] ► {opcion}")
            time.sleep(0.1)
        opcion = input("\nSeleccione una opcion --> ")
        
        if opcion == "1":
            agregar_libro()
        elif opcion == "2":
            listar_libros()
        elif opcion == "3":
            buscar_libro()
        elif opcion == "4":
            ordenar_libros_anio()
        elif opcion == "5":
            break
        else:
            print("[Opción no válida. Intente nuevamente]")

# FIN DE GESTION DE LIBROS
##################################################################################

def registrar_socio():              # Registra un nuevo socio en la biblioteca
    limpiar()
    print("╔═══════════════════════════════════╗")
    print("║       Registrar nuevo socio       ║")
    print("╠═══════════════════════════════════╝")

    while True:                     # Validación de DNI (único y formato correcto)
        dni = input("║DNI (sin puntos): ")
        if dni.isdigit() and len(dni) >= 7 and len(dni) <= 8:           # Verificar si el DNI ya existe
            existe = False
            for socio in socios:
                if socio["dni"] == dni:
                    existe = True
                    break
            if not existe:
                break
            else:
                print("[Error: Ya existe un socio con este DNI]")
        else:
            print("[Error: El DNI debe tener entre 7 y 8 dígitos numéricos]")

    while True:                     # Validacion de nombre (no vacío)
        nombre = input("║Nombre completo: ").strip()
        if nombre:
            break
        else:
            print("[Error: El nombre no puede estar vacío]")
    

    while True:                     # Validacion de edad (numero positivo entre 5 y 120)
        try:
            edad = int(input("║Edad: "))
            if 5 <= edad <= 120:
                break
            else:
                print("Error: La edad debe estar entre 5 y 120 años.")
        except ValueError:
            print("[Error: Debe ingresar un número valido]")

    while True:                     # Validacion de email (formato básico)
        email = input("║Email: ").strip()
        if "@" in email and "." in email and len(email) >= 5:
            break
        else:
            print("[Error: Ingrese un email válido]")

    socio = {                       # Crear diccionario con los datos del socio
        "dni": dni,
        "nombre": nombre,
        "edad": edad,
        "email": email,
        "activo": True,
        "prestamos": 0
    }

    socios.append(socio)
    print(f"║\n║[✔ - Socio '{nombre}' registrado exitosamente]")
    input("║\n[ENTER] para regresar ↩  ↩ ")

def listar_socios():                # Muestra todos los socios registrados
    limpiar()
    print("╔═══════════════════════════════════╗")
    print("║         Listado de Socios         ║")
    print("╠═══════════════════════════════════╝")
    if not socios:
        print("No hay socios registrados.")
        return

    for i, socio in enumerate(socios, 1):
        estado = "Activo" if socio["activo"] else "Inactivo"
        print(f"║{i} {socio['nombre']} (DNI: {socio['dni']})")
        print(f"║    Edad: {socio['edad']}\n║   Email: {socio['email']}")
        print(f"║    Estado: {estado}, Préstamos activos: {socio['prestamos']}")
        print("╠════════════════════════════════════")
    input("\n[ENTER] para regresar ↩  ↩ ")

def buscar_socio():                 # Busca socios por nombre
    limpiar()
    print("╔══════════════════════════════════╗")
    print("║           Buscar Socio           ║")
    print("╠══════════════════════════════════╝")
    if not socios:
        print("No hay socios registrados.")
        return

    termino = input("║Ingrese término de búsqueda (nombre o DNI): ").lower()
    encontrados = []

    for socio in socios:
        if (termino in socio["nombre"].lower() or 
            termino == socio["dni"].lower()):
            encontrados.append(socio)

    if encontrados:
        print(f"║\n║Se encontraron {len(encontrados)} socios:")
        for i, socio in enumerate(encontrados, 1):
            print(f"║{i}. {socio['nombre']} (DNI: {socio['dni']})")
        input("\n[ENTER] para regresar ↩ ")
    else:
        print("No se encontraron socios con ese término de búsqueda.")
        input("\n[ENTER] para regresar ↩ ")

def gestion_socios():               # Menú para la gestión de socios
    while True:
        limpiar()
        print("╔═══════════════════════════════════╗")
        print("║         Gestion de Socios         ║")
        print("╠═══════════════════════════════════╝")
        menuSocio = ["Registrar nuevo socio", "Listar todos los socios", "Buscar socio por nombre", "volver al menu principal"]
        for i, opcion in enumerate(menuSocio):
            print(f"║[{i+1}] ► {opcion}")
            time.sleep(0.1)
        opcion = input("Seleccione una opción --> ")
        
        match opcion:
            case "1":
                registrar_socio()
            case "2":
                listar_socios()
            case "3":
                buscar_socio()
            case "4":
                break
            case _:
                print("[Opción no válida. Intente nuevamente]")

# FIN DE GESTION DE SOCIOS
##################################################################################

def registrar_prestamo():           # Registra un nuevo préstamo de libro
    limpiar()
    print("╔══════════════════════════════════╗")
    print("║     Registrar nuevo prestamo     ║")
    print("╠══════════════════════════════════╝")

    if not libros:
        print("Error: No hay libros registrados.")
        input("\n[ENTER] para regresar ↩ ")
        return

    if not socios:
        print("Error: No hay socios registrados.")
        input("\n[ENTER] para regresar ↩ ")
        return

    dni = input("║Ingrese DNI del socio: ")                 # Buscar socio
    socio_encontrado = None

    for socio in socios:
        if socio["dni"] == dni and socio["activo"]:
            socio_encontrado = socio
            break

    if not socio_encontrado:
        print("Error: No se encontró socio activo con ese DNI.")
        input("\n[ENTER] para regresar ↩ ")
        return

    termino = input("║Ingrese título o ISBN del libro: ")           # Buscar libro
    libros_encontrados = []

    for libro in libros:
        if (termino.lower() in libro["titulo"].lower() or 
            termino == libro["isbn"]):
            libros_encontrados.append(libro)

    if not libros_encontrados:
        print("Error: No se encontraron libros con ese criterio.")
        input("\n[ENTER] para regresar ↩ ")
        return

    print("║\n║Libros encontrados:")
    for i, libro in enumerate(libros_encontrados, 1):
        print(f"║{i}. {libro['titulo']} - Disponibles: {libro['disponibles']}/{libro['ejemplares']}")

    while True:                         # Seleccionar libro
        try:
            seleccion = int(input("║Seleccione el número del libro a prestar: ")) - 1
            if 0 <= seleccion < len(libros_encontrados):
                libro_seleccionado = libros_encontrados[seleccion]
                break
            else:
                print("Error: Selección fuera de rango.")
        except ValueError:
            print("Error: Ingrese un número válido.")

    if libro_seleccionado["disponibles"] <= 0:                    # Verificar disponibilidad
        print("Error: No hay ejemplares disponibles de este libro.")
        return

    prestamo = {                           # Registrar préstamo
        "id": len(prestamos) + 1,
        "dni_socio": socio_encontrado["dni"],
        "isbn_libro": libro_seleccionado["isbn"],
        "fecha_prestamo": "hoy",                # puedo poner el import datetime (datetime.now())
        "devuelto": False
    }

    libro_seleccionado["disponibles"] -= 1                  # Actualizar contadores
    socio_encontrado["prestamos"] += 1
    prestamos.append(prestamo)

    limpiar()
    print("╔══════════════════════════════════╗")
    print("║ Prestamo registrado exitosamente ║")
    print("╠══════════════════════════════════╝")
    print(f"║* Socio ► {socio_encontrado['nombre']}")
    print(f"║* Libro ► {libro_seleccionado['titulo']}")
    print(f"║* Ejemplares disponibles ahora ►► [{libro_seleccionado['disponibles']}/{libro_seleccionado['ejemplares']}]")
    input("\n[ENTER] para regresar ↩ ")

def registrar_devolucion():                    # Registra la devolución de un libro prestado
    limpiar()
    print("╔══════════════════════════════════╗")
    print("║       Registrar devolucion       ║")
    print("╠══════════════════════════════════╝")

    if not prestamos:
        print("No hay préstamos registrados.")
        return

    dni = input("║Ingrese DNI del socio: ")                    # Buscar préstamos activos
    prestamos_activos = []

    for prestamo in prestamos:
        if prestamo["dni_socio"] == dni and not prestamo["devuelto"]:
            prestamos_activos.append(prestamo)

    if not prestamos_activos:
        print("No se encontraron préstamos activos para este socio.")
        return

    print("║\n║Préstamos activos:")
    for i, prestamo in enumerate(prestamos_activos, 1):
        # Buscar información del libro
        libro = next((l for l in libros if l["isbn"] == prestamo["isbn_libro"]), None)
        titulo = libro["titulo"] if libro else "Libro no encontrado"
        print(f"║{i}. ID: {prestamo['id']} - Libro: {titulo}")

    while True:                       # Seleccionar préstamo a devolver
        try:
            seleccion = int(input("║Seleccione el número del préstamo a devolver: ")) - 1
            if 0 <= seleccion < len(prestamos_activos):
                prestamo_devolver = prestamos_activos[seleccion]
                break
            else:
                print("Error: Selección fuera de rango.")
        except ValueError:
            print("Error: Ingrese un número válido.")

    prestamo_devolver["devuelto"] = True                     # Marcar como devuelto

    libro = next((l for l in libros if l["isbn"] == prestamo_devolver["isbn_libro"]), None)    # Actualizar contadores
    if libro:
        libro["disponibles"] += 1

    socio = next((s for s in socios if s["dni"] == prestamo_devolver["dni_socio"]), None)
    if socio:
        socio["prestamos"] -= 1

    limpiar()
    print("╔══════════════════════════════════╗")
    print("║Devolucion registrada exitosamente║")
    print("╚══════════════════════════════════╝")
    time.sleep(3)
    input("\n[ENTER] para regresar ↩ ")

def listar_prestamos_activos():                 #Lista todos los préstamos activos
    limpiar()
    print("╔══════════════════════════════════╗")
    print("║         Prestamos Activos        ║")
    print("╠══════════════════════════════════╝")

    activos = [p for p in prestamos if not p["devuelto"]]

    if not activos:
        print("║No hay préstamos activos.")
        input("\n[ENTER] para regresar ↩ ")
        return

    for prestamo in activos:                    # Buscar información del socio
        socio = next((s for s in socios if s["dni"] == prestamo["dni_socio"]), None)
        nombre_socio = socio["nombre"] if socio else "Socio no encontrado"

        libro = next((l for l in libros if l["isbn"] == prestamo["isbn_libro"]), None)      # Buscar información del libro
        titulo_libro = libro["titulo"] if libro else "Libro no encontrado"

        print(f"║ID: {prestamo['id']}")
        print(f"║ * Socio: {nombre_socio} (DNI: {prestamo['dni_socio']})")
        print(f"║ * Libro: {titulo_libro} (ISBN: {prestamo['isbn_libro']})")
        print(f"║ * Fecha préstamo: [{prestamo['fecha_prestamo']}]")
        print("╠═══════════════════════════════════")
    input("\n[ENTER] para regresar ↩ ")

def gestion_prestamos():            # Menú para la gestión de préstamos
    while True:
        limpiar()
        print("╔══════════════════════════════════╗")
        print("║       Gestion de Prestamos       ║")
        print("╠══════════════════════════════════╝")
        prestamosLista = ["Registrar nuevo prestamo", "Registrar devolucion", "Listar prestamos activos", "Volver al menu principal"]
        for i, opcion in enumerate(prestamosLista):
            print(f"║[{i+1}] ► {opcion}")
            time.sleep(0.1)
            
        opcion = input("\nSeleccione una opción --> ")
        if opcion == "1":
            registrar_prestamo()
        elif opcion == "2":
            registrar_devolucion()
        elif opcion == "3":
            listar_prestamos_activos()
        elif opcion == "4":
            break
        else:
            print("[Opción no válida. Intente nuevamente]")

# FIN DE GESTION DE PRESTAMOS
##################################################################################

def libros_populares():                     # Muestra los libros más prestados
    limpiar()
    print("╔══════════════════════════════════╗")
    print("║        Libros mas populares      ║")
    print("╠══════════════════════════════════╝")

    if not prestamos:
        print("No hay préstamos registrados.")
        return

    contador = {}                   # Contar préstamos por libro
    for prestamo in prestamos:
        isbn = prestamo["isbn_libro"]
        contador[isbn] = contador.get(isbn, 0) + 1

# Ordenar libros por cantidad de préstamos (usando sorted con lambda)
    libros_ordenados = sorted(libros, key=lambda x: contador.get(x["isbn"], 0), reverse=True)    

    print("║Top 5 libros mas prestados\n║")
    print("╠════════════════════════════════════")
    for i, libro in enumerate(libros_ordenados[:5], 1):
        print(f"║[{i}] {libro['titulo']} ({libro['autor']})")
        print(f"║    ISBN: {libro['isbn']}\n║    Préstamos: {contador.get(libro['isbn'], 0)}")
        print(f"║    Disponibles: {libro['disponibles']}/{libro['ejemplares']}")
        print("╠═══════════════════════════════════")
    input("\n[ENTER] para regresar ↩ ")

def estadisticas_genero():                  # Muestra estadísticas por género literario
    limpiar()
    print("╔══════════════════════════════════╗")
    print("║     Estadísticas por Genero      ║")
    print("╠══════════════════════════════════╝")

    if not libros:
        print("No hay libros registrados.")
        return

    generos = {}                             # Contar libros y ejemplares por género
    for libro in libros:
        genero = libro["genero"]
        if genero not in generos:
            generos[genero] = {
                "libros": 0,
                "ejemplares": 0,
                "disponibles": 0
            }
        generos[genero]["libros"] += 1
        generos[genero]["ejemplares"] += libro["ejemplares"]
        generos[genero]["disponibles"] += libro["disponibles"]

    print("║Estadísticas por género literario")          # Mostrar estadísticas
    for genero, datos in generos.items():
        print(f"║\n║► Género: {genero}")
        print(f"║   * Cantidad de libros: {datos['libros']}")
        print(f"║   * Total ejemplares: {datos['ejemplares']}")
        print(f"║   * Ejemplares disponibles: {datos['disponibles']}")
        porcentaje = (datos["disponibles"] / datos["ejemplares"]) * 100 if datos["ejemplares"] > 0 else 0
        print(f"║   * Porcentaje disponible: {porcentaje:.1f}%")
        print("╠═══════════════════════════════════")
    input("\n[ENTER] para regresar ↩ ")

def socios_activos():                           # Muestra los socios con más préstamos
    limpiar()
    print("╔══════════════════════════════════╗")
    print("║        Socios mas activos        ║")
    print("╠══════════════════════════════════╝")

    if not socios:
        print("No hay socios registrados.")
        return

    # Ordenar socios por cantidad de préstamos (usando sorted con lambda)
    socios_ordenados = sorted(socios, key=lambda x: x["prestamos"], reverse=True)

    print("║Top 5 socios más activos\n║")
    print("╠═══════════════════════════════════")
    for i, socio in enumerate(socios_ordenados[:5], 1):
        print(f"║[{i}] {socio['nombre']} (DNI: {socio['dni']})")
        print(f"║    Email: {socio['email']}")
        print(f"║    Préstamos activos: {socio['prestamos']}")  
        print("╠═══════════════════════════════════")     
    input("\n[ENTER] para regresar ↩ ")

def reportes_estadisticas():                    #Muestra reportes y estadísticas
    while True:
        limpiar()
        print("╔══════════════════════════════════╗")
        print("║      Reportes y Estadisticas     ║")
        print("╠══════════════════════════════════╝")
        reportEstadisLista = ["Libros mas populares", "Estadisticas por genero", "Socios mas activos", "Volver al menu principal"]
        for i, opcion in enumerate(reportEstadisLista):
            print(f"║[{i+1}] ► {opcion}")
            time.sleep(0.1)
        opcion = input("\nSeleccione una opción -> ")
        match opcion:
            case "1":
                libros_populares()
            case "2":
                estadisticas_genero()
            case "3":
                socios_activos()
            case "4":
                break
            case _:
                print("Opción no válida. Intente nuevamente.")

# FIN DE GESTION DE RESPORTES Y ESTADISTICAS
##################################################################################

def main():                             # Función principal del programa
    limpiar()
    print("\n\n\nBIENVENIDO AL SISTEMA DE GESTION DE BIBLIOTECA")
    time.sleep(2)

    # Datos de ejemplo 
    cargar_datos_ejemplo()

    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opcion --> ")
        match opcion:
            case "1":
                gestion_libros()               
            case "2":
                gestion_socios()
            case "3":
                gestion_prestamos()
            case "4":
                reportes_estadisticas()
            case "5":
                limpiar()
                print("""\n====================================================\nGracias por usar el Sistema de Gestión de Biblioteca\n====================================================""")
                break
            case _:
                limpiar()
                print("╔════════════════════════════════════╗")
                print("║Opcion no valida. Intente nuevamente║")
                print("╚════════════════════════════════════╝")
                time.sleep(1)
                input("\n[ENTER] para regresar ↩ ")

# FIN DE MAIN
##################################################################################







def cargar_datos_ejemplo():
    #Carga datos de ejemplo para pruebas
    global libros, socios, prestamos
    
    # Libros de ejemplo
    libros_ejemplo = [
        {
            "isbn": "9788498387081",
            "titulo": "Cien años de soledad",
            "autor": "Gabriel García Márquez",
            "anio": 1967,
            "genero": "Novela",
            "ejemplares": 5,
            "disponibles": 3
        },
        {
            "isbn": "9788437604947",
            "titulo": "Rayuela",
            "autor": "Julio Cortázar",
            "anio": 1963,
            "genero": "Novela",
            "ejemplares": 3,
            "disponibles": 2
        },
        {
            "isbn": "9789507315950",
            "titulo": "Ficciones",
            "autor": "Jorge Luis Borges",
            "anio": 1944,
            "genero": "Ciencia Ficción",
            "ejemplares": 4,
            "disponibles": 4
        },
        {
            "isbn": "9789875666471",
            "titulo": "El Aleph",
            "autor": "Jorge Luis Borges",
            "anio": 1949,
            "genero": "Ciencia Ficción",
            "ejemplares": 3,
            "disponibles": 1
        },
        {
            "isbn": "9789500757047",
            "titulo": "La invención de Morel",
            "autor": "Adolfo Bioy Casares",
            "anio": 1940,
            "genero": "Ciencia Ficción",
            "ejemplares": 2,
            "disponibles": 2
        }
    ]
    
    # Socios de ejemplo
    socios_ejemplo = [
        {
            "dni": "12345678",
            "nombre": "Juan Pérez",
            "edad": 35,
            "email": "juan@example.com",
            "activo": True,
            "prestamos": 1
        },
        {
            "dni": "23456789",
            "nombre": "María González",
            "edad": 28,
            "email": "maria@example.com",
            "activo": True,
            "prestamos": 2
        },
        {
            "dni": "34567890",
            "nombre": "Carlos López",
            "edad": 42,
            "email": "carlos@example.com",
            "activo": False,
            "prestamos": 0
        }
    ]
    
    # Préstamos de ejemplo
    prestamos_ejemplo = [
        {
            "id": 1,
            "dni_socio": "12345678",
            "isbn_libro": "9788498387081",
            "fecha_prestamo": "2023-10-01",
            "devuelto": False
        },
        {
            "id": 2,
            "dni_socio": "23456789",
            "isbn_libro": "9788437604947",
            "fecha_prestamo": "2023-10-05",
            "devuelto": False
        },
        {
            "id": 3,
            "dni_socio": "23456789",
            "isbn_libro": "9789875666471",
            "fecha_prestamo": "2023-10-10",
            "devuelto": True
        }
    ]
    
    libros.extend(libros_ejemplo)
    socios.extend(socios_ejemplo)
    prestamos.extend(prestamos_ejemplo)



main()