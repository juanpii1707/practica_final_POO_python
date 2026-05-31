from datetime import datetime
# creamos la clase venta 
class Venta:
    def __init__(self, cliente, lista_productos):  # Método especial con instancia self y los atributos 
        self.cliente = cliente                     # El atributo cliente donde registramos los datos los del cliente como nombre en la clase 'cliente'
        self.lista_productos = lista_productos      # El atributo lista producto, donde mostraremos la lista de productos, cada producto está en la clase producto con sus atributos
        self.fecha = datetime.now()                # El atributo fecha para mostrar la fecha de la venta en el instante de la compra, para ello importamos 'datetime'
        self.total = self.calcular_total()         # Un atributo total que para ello usaremos un método llamado calcular total, que no creamos en está línea
        
    def calcular_total(self):                      # Aqui creamos el método para calcular total de todos los productos de los clientes, separado por cliente y lo que compré 
        return sum(producto.precio for producto  in self.lista_productos)   # Con producto.precio(la clase producto seguido de su atributo precio para el producto en la lista de productos) recorremos el producto en la lista_producto
                                                                            # Lo que hacemos es sumar el precio de los productos de la lista, y así obtenemos un total, que será el total de ventas de los productos que compra el cliente
                                                                           
    def registrar_ventas(self):
        self.cliente.registrar_compra(self)         # Con la forma clase.método(la instancia), todos datos en la clase cliente
        return f"Venta registrada: {self.mostrar_informacion()}"            # Aquí mostramos la informacion en el método mostarr informacion, que será el cliente y la lista de productos con su nombre propio
    
    def mostrar_informacion(self):
        productos = " , ".join([producto.nombre for producto in self.lista_productos])  # En la clase producto del atributo nombre(nombre de los productos) para la clase producto dentro del atributo lista de productos(de la clase venta)
                                                                                        # en la lista productos, unimos(join) cada producto de la lista separado con una coma 
        return f"Cliente: {self.cliente.nombre}, Lista de Productos: {productos}, Total: {self.total}"