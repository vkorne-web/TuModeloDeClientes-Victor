# cliente.py
class Cliente:
    """
    Clase que modela un cliente de una página de compras.
    """
    
    # Atributo de clase (compartido por todos los clientes)
    descuento_global = 0.05  # 5% de descuento para todos
    
    # Contador de instancias (opcional)
    total_clientes = 0
    
    def __init__(self, nombre, email, telefono, direccion):
        """
        Constructor: inicializa los atributos de instancia.
        """
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self.direccion = direccion
        self.historial_compras = []  # Lista vacía para guardar compras
        self.puntos_fidelidad = 0
        
        # Incrementar contador de clientes
        Cliente.total_clientes += 1
    
    def __str__(self):
        """
        Método mágico str: define cómo se representa el objeto como string.
        """
        return f"Cliente: {self.nombre} ({self.email})"
    
    # ----- MÉTODOS PROPIOS (fuera de los mágicos) -----
    
    def realizar_compra(self, monto, productos):
        """
        Registra una compra realizada por el cliente.
        
        Args:
            monto (float): Total de la compra
            productos (list): Lista de productos comprados
        
        Returns:
            float: Monto final con descuento aplicado
        """
        # Aplicar descuento global
        descuento_aplicado = monto * Cliente.descuento_global
        monto_final = monto - descuento_aplicado
        
        # Registrar en historial
        compra = {
            'monto': monto,
            'monto_final': monto_final,
            'productos': productos,
            'puntos_ganados': int(monto // 100)  # 1 punto por cada 100 unidades
        }
        self.historial_compras.append(compra)
        
        # Acumular puntos
        self.puntos_fidelidad += compra['puntos_ganados']
        
        return monto_final
    
    def canjear_puntos(self, puntos_necesarios):
        """
        Permite canjear puntos de fidelidad por un beneficio.
        
        Args:
            puntos_necesarios (int): Puntos requeridos para el canje
        
        Returns:
            bool: True si se pudo canjear, False si no tiene suficientes puntos
        """
        if self.puntos_fidelidad >= puntos_necesarios:
            self.puntos_fidelidad -= puntos_necesarios
            print(f"¡{self.nombre} canjeó {puntos_necesarios} puntos!")
            return True
        else:
            print(f"Puntos insuficientes. Tienes {self.puntos_fidelidad}, necesitas {puntos_necesarios}")
            return False
    
    def mostrar_resumen(self):
        """
        Muestra un resumen completo del cliente.
        """
        print("\n" + "="*40)
        print(f"Resumen del {self}")
        print(f"Teléfono: {self.telefono}")
        print(f"Dirección: {self.direccion}")
        print(f"Puntos de fidelidad: {self.puntos_fidelidad}")
        print(f"Compras realizadas: {len(self.historial_compras)}")
        print(f"Descuento aplicable: {Cliente.descuento_global * 100}%")
        print("="*40)