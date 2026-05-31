# crwamos la clase cliente
class Cliente:
    def __init__(self, nombre, direccion, telefono):     # usamos el método especial iniciador o llmado magic method
        self.nombre = nombre                             # Atributo nombre
        self.direccion = direccion                       # Atributo direccion
        self.telefono = telefono                         # Atributo teléfono
        self.historial_compras = []                      # Atributo vacio al inicio
        
    def actualizar_informacion(self, direccion  = None, telefono = None):   # método actualizar informacion dentro de la clase
        if direccion:                                                       # Para actualizar informacion de direccion
            self.direccion = direccion         
        if telefono:                                                         # Para actualizar informacion de telefono
            self.direccion = telefono
            
    def registrar_compra(self, compra):
        self.historial_compras.append(compra)            # al historial de compras le añadimos(append) la compra que haga el cliente   
        
    def mostrar_informacion(self, ):
        return f"Cliente: {self.nombre} , Dirección: {self.direccion} , Teléfono: {self.telefono}"