# creamos la clase inventario
class Inventario:
    def __init__(self):                     # Método especial inicializador
        self.lista_productos = []           # la lista de productos vacía, donde agregaremos los productos a nuestro inventario 
        
    def agregar_producto(self, producto):   # método agregar producto para agregar productos a nustra lista de productos de inventario
        self.lista_productos.append(producto)  # en la lista de productos que creamos vácia, agregamos productos
        
    def actualizar_inventario(self, producto, cantidad):   # El método actualizar inventario para actualizar el inventario
        for prod in  self.lista_productos:                 # para la variable no definida 'prod'en la lista de productos(atributo de la clase), que estará en la lista de productos
            if prod.nombre == producto.nombre:             # Sí nombre del producto(prod) es igual al nombre del producto(variable definida en clase producto), 
                prod.actualizar_cantidad(cantidad)         # actualizamos la cantidad agregada a ese mismo producto de la lista producto
                
    def generar_alerta(self, umbral_minimo):
        alertas = [prod.nombre for prod in self.lista_productos if prod.cantidad < umbral_minimo]  # la lista 'alerta', donde de: 'nombre del producto(variable prod)' para(de) 'prod' in(dentro de) la lista de productos de clase inventario
                                                                                                   # Esto nos mostrará un lista de nombre de productos de la variable prod.nombre, sí(conditional)
                                                                                                   # la cantidad de ese producto(prod) es menor al umbral mínimo se generará una alerta lo cual nos avisará que hay poco stock de un producto de nuestra lista en el inventario  
        return f"Producto/s con bajo stock, por debajo del mínimo: {' , '.join(alertas)}"  if alertas else "No hay producto por debajo del mínimo"                                                                                         