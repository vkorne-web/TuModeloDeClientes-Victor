# main.py
"""
Programa principal para probar el modelado de clientes.
"""
from modelo_clientes import Cliente, validar_email, formatear_nombre, listar_todos_clientes

def main():
    print("="*50)
    print("SISTEMA DE GESTIÓN DE CLIENTES")
    print("="*50)
    
    # Lista para almacenar clientes
    clientes = []
    
    # Crear clientes de ejemplo
    print("\nCreando clientes de ejemplo...")
    
    cliente1 = Cliente(
        nombre="juan perez",
        email="juan@example.com",
        telefono="555-1234",
        direccion="Calle Falsa 123, Ciudad"
    )
    
    cliente2 = Cliente(
        nombre="maria gomez",
        email="maria@example.com", 
        telefono="555-5678",
        direccion="Avenida Siempre Viva 742, Ciudad"
    )
    
    clientes.extend([cliente1, cliente2])
    
    # Probar el método __str__
    print(f"\nClientes creados:")
    print(f"   - {cliente1}")
    print(f"   - {cliente2}")
    
    # Probar el método realizar_compra
    print("\n" + "="*40)
    print("REALIZANDO COMPRAS")
    print("="*40)
    
    monto_final1 = cliente1.realizar_compra(
        monto=350.00,
        productos=["Laptop", "Mouse", "Teclado"]
    )
    print(f"\n{cliente1.nombre} compró por ${350.00}")
    print(f"Descuento aplicado: ${350.00 * Cliente.descuento_global}")
    print(f"Total a pagar: ${monto_final1}")
    print(f"Puntos acumulados: {cliente1.puntos_fidelidad}")
    
    monto_final2 = cliente2.realizar_compra(
        monto=120.00,
        productos=["Libro", "Cuaderno"]
    )
    print(f"\n{cliente2.nombre} compró por ${120.00}")
    print(f"Total a pagar: ${monto_final2}")
    
    # Probar el método canjear_puntos
    print("\n" + "="*40)
    print("CANJE DE PUNTOS")
    print("="*40)
    
    cliente1.canjear_puntos(3)  # Debería funcionar (tiene 3 puntos)
    cliente1.canjear_puntos(10) # Debería fallar
    
    # Probar el método mostrar_resumen
    cliente1.mostrar_resumen()
    cliente2.mostrar_resumen()
    
    # Probar funciones del módulo utils
    print("\n" + "="*40)
    print("FUNCIONES UTILITARIAS")
    print("="*40)
    
    email_test = "test@example.com"
    print(f"Email '{email_test}' válido? {validar_email(email_test)}")
    
    nombre_formateado = formatear_nombre("pedro lopez garcia")
    print(f"Nombre formateado: '{nombre_formateado}'")
    
    # Listar todos los clientes
    listar_todos_clientes(clientes)
    
    # Mostrar estadísticas
    print(f"\nEstadísticas:")
    print(f"   Total de clientes creados: {Cliente.total_clientes}")
    print(f"   Descuento global actual: {Cliente.descuento_global * 100}%")
    
    print("\nPrograma finalizado correctamente.")

if __name__ == "__main__":
    main()