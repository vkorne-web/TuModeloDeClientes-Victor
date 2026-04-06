# pre_entrega1.py - Sistema de autenticación de usuarios

basededatos = {
    'victor': 'dragon643',
    'pedro': 'coderhouse777',
}

def mostrar_menu():
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Guardar usuario")
    print("2. Login")
    print("3. Mostrar usuarios")
    print("4. Salir")

def guardar():
    usuario = input("Ingrese nuevo usuario: ")
    if usuario in basededatos:
        print("El usuario ya existe.")
        return
    contraseña = input("Ingrese contraseña: ")
    basededatos[usuario] = contraseña
    print("Usuario guardado con éxito.")

def login():
    usuario = input("Usuario: ")
    contraseña = input("Contraseña: ")
    if usuario in basededatos and basededatos[usuario] == contraseña:
        print("Login correcto. Bienvenido.")
    else:
        print("Usuario o contraseña incorrectos.")

def mostrar():
    print("\n--- BUSCAR USUARIOS ---")
    filtro = input("Ingrese texto para filtrar (vacío para mostrar todos): ").lower()
    encontrados = False
    for user in basededatos:
        if filtro in user.lower():
            print(f"Usuario: {user}")
            encontrados = True
    if not encontrados:
        print("No se encontraron usuarios con ese filtro.")

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == '1':
            guardar()
        elif opcion == '2':
            login()
        elif opcion == '3':
            mostrar()
        elif opcion == '4':
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    main()