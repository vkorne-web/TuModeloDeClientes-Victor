# __init__.py
from .cliente import Cliente
from .utils import validar_email, formatear_nombre, listar_todos_clientes

__all__ = ['Cliente', 'validar_email', 'formatear_nombre', 'listar_todos_clientes']