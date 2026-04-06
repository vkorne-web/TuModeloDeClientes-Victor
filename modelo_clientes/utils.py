# utils.py
"""
Módulo con funciones auxiliares para el manejo de clientes.
"""

def validar_email(email):
    """
    Valida que el email tenga formato básico correcto.
    
    Args:
        email (str): Email a validar
    
    Returns:
        bool: True si es válido, False si no
    """
    if '@' in email and '.' in email:
        return True
    return False

def formatear_nombre(nombre):
    """
    Formatea el nombre: capitaliza primera letra de cada palabra.
    
    Args:
        nombre (str): Nombre a formatear
    
    Returns:
        str: Nombre formateado
    """
    return ' '.join([palabra.capitalize() for palabra in nombre.split()])

def listar_todos_clientes(lista_clientes):
    """
    Muestra una lista formateada de todos los clientes.
    
    Args:
        lista_clientes (list): Lista de objetos Cliente
    """
    if not lista_clientes:
        print("No hay clientes registrados.")
        return
    
    print("\n" + "="*50)
    print("LISTA DE CLIENTES REGISTRADOS")
    print("="*50)
    for i, cliente in enumerate(lista_clientes, 1):
        print(f"{i}. {cliente}")
    print("="*50)