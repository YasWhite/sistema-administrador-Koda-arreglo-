def mostrar_menu():
    print("\n" + "="*35)
    print("      SISTEMA ADMINISTRADOR KODA     ")
    print("="*35)
    print("1. Introducir Nuevo Libro")
    print("2. Modificar Datos de un Libro")
    print("3. Imprimir Catálogo de Libros")
    print("4. Salir del Sistema")
    print("="*35)

def introducir_registro(catalogo):
    print("\n--- Registrar Nuevo Libro en KODA ---")
    titulo = input("Ingrese el título del libro: ")
    autor = input("Ingrese el autor: ")
    genero = input("Ingrese el género o categoría: ")
    
    # Validación para evitar que el programa falle si no se introduce un número
    try:
        anio = int(input("Ingrese el año de publicación: "))
    except ValueError:
        print("Año no válido. Se registrará como 0.")
        anio = 0
        
    # Generar un ID único autoincremental
    id_libro = len(catalogo) + 1 
    
    # Guardar los datos en el diccionario
    catalogo[id_libro] = {
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "anio": anio
    }
    print(f"\n¡Éxito! El libro '{titulo}' ha sido agregado al catálogo con el ID: {id_libro}.")

def modificar_registro(catalogo):
    print("\n--- Modificar Libro Existente ---")
    try:
        id_libro = int(input("Ingrese el ID del libro que desea modificar: "))
    except ValueError:
        print("ID no válido. Debe ser un número.")
        return

    if id_libro in catalogo:
        print(f"\nModificando los datos del ID {id_libro} (Actual: {catalogo[id_libro]['titulo']})")
        titulo = input("Ingrese el nuevo título: ")
        autor = input("Ingrese el nuevo autor: ")
        genero = input("Ingrese el nuevo género: ")
        
        try:
            anio = int(input("Ingrese el nuevo año de publicación: "))
        except ValueError:
            print("Año no válido. Se mantendrá en 0.")
            anio = 0
            
        # Actualizar los datos correspondientes al ID
        catalogo[id_libro] = {
            "titulo": titulo,
            "autor": autor,
            "genero": genero,
            "anio": anio
        }
        print(f"\n¡Éxito! El registro del ID {id_libro} fue actualizado correctamente.")
    else:
        print("\n❌ Error: El ID ingresado no existe en el catálogo de KODA.")

def imprimir_lista(catalogo):
    print("\n=======================================================")
    print("                CATÁLOGO ACTUAL DE KODA                ")
    print("=======================================================")
    if catalogo:
        for id_libro, datos in catalogo.items():
            print(f"ID: {id_libro} | Título: {datos['titulo']} | Autor: {datos['autor']}")
            print(f"   Género: {datos['genero']} | Año: {datos['anio']}")
            print("-" * 55)
    else:
        print("El catálogo está vacío. No hay libros registrados de momento.")
    print("=======================================================\n")

def main():
    # El catálogo inicia completamente en blanco listo para recibir datos reales
    catalogo = {}
    
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-4): ")
        
        if opcion == '1':
            introducir_registro(catalogo)
        elif opcion == '2':
            modificar_registro(catalogo)
        elif opcion == '3':
            imprimir_lista(catalogo)
        elif opcion == '4':
            print("\nCerrando el Sistema de Administración de KODA. ¡Hasta luego!")
            break
        else:
            print("\n⚠ Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    main()