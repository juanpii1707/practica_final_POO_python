from clases.mascotas import Perro, Gato


# ---------------------------------------------------------------------
# MASCOTA
# ---------------------------------------------------------------------
# Funciones para la interfaz de consola:
# Creamos para ello el método para registrar los datos de la mascota en la consola, con 'input'
def registrar_mascota():
    tipo =   input("Ingrese tipo de mascota (Perro/Gato): ").strip().lower()
    # strip(tira, línea):para que no haya espacios y lower: para que seá en minúscula
    nombre = input(
        "Nombre de mascota: "
    )  # strip:para que no haya espacios y lower: para que seá en minúscula
    edad = input(
        "Edad de mascota: "
    )  # strip:para que no haya espacios y lower: para que seá en minúscula
    salud = input(
        "Salud de mascota: "
    )  # strip:para que no haya espacios y lower: para que seá en minúscula
    precio = float(input("Precio de mascota: "))

    if tipo == "perro":
        raza = input("Raza del perro: ")  # Ingresamos la raza del perro
        nivel_energia = input("Nivel de energía del perro: ")
        mascota = Perro(
            nombre, edad, salud, tipo, precio, raza, nivel_energia
        )  # Instanciamos el objeto mascota, con los atributos de la clase mascota(superclase) y los propios
    elif tipo == "gato":
        raza = input("Raza de gato: ")  # Ingresamos la raza del gato
        independencia = input("Nivel de Independencia del gato: ")
        mascota = Gato(
            nombre, edad, salud, tipo, precio, raza, independencia
        )  # Instanciamos el objeto mascota, con los atributos de la clase mascota(superclase) y los propios
    else:
        print(
            "Tipo de mascota no reconocida"
        )  # Sino es ni perro ni gato, será otro tipo de mascota no creada

    return mascota


from clases.cliente import Cliente


# ---------------------------------------------------------------------
# CLIENTE
# ---------------------------------------------------------------------
# Funciones para la interfaz de consola:
# Creamos para ello el método para registrar los datos del cliente en la consola, con 'input'
def registrar_cliente():
    nombre = input(
        "Nombre del cliente: "
    )  # strip:para que no haya espacios y lower: para que seá en minúscula
    direccion = input(
        "Dirección del cliente: "
    )  # strip:para que no haya espacios y lower: para que seá en minúscula
    telefono = input(
        "Teléfono del cliente: "
    )  # strip:para que no haya espacios y lower: para que seá en minúscula
    cliente = Cliente(
        nombre, direccion, telefono
    )  # instanciamos, con los datos que recibimos, el objeto cliente con sus atributos que son datos
    return cliente


from clases.producto import Producto


# ---------------------------------------------------------------------
# PRODUCTO
# ---------------------------------------------------------------------
def registrar_producto():
    nombre = input("Nombre del Producto: ")
    categoria = input("Categoría del Producto: ")
    precio = float(input("Precio del Producto: "))
    cantidad = int(input("Cantidad del Producto: "))
    producto = Producto(nombre, categoria, precio, cantidad)
    return producto


from clases.inventario import Inventario
from clases.venta import Venta


# ---------------------------------------------------------------------
# VENTAS
# ---------------------------------------------------------------------
def registrar_ventas(
    clientes, inventario
):  # Para el método registrar ventas necesitamos sí o si los datos de los clientes y el inventario
    nombre_cliente = input(
        "Nombre del cliente: "
    )  # Ingresamos el nombre del cliente, que se guarda para comparar con otros clientes y ver si lo tenemos en los datos
    cliente = next(
        (c for c in clientes if c.nombre == nombre_cliente), None
    )  # Next(para buscar): es un método que devuelve un ítem de iterador 'i', en la lista de clientes buscamos si el cliente compro ya antes, sino no devuelve nada(None)
    if not cliente:  # Sí no lo encuentra, nos dirá que el cliente no está registrado
        print("Cliente no registrado")
        return

    productos = []  # Creamos una lista vacía para productos

    # Ponemos 'while' para que pongamos los productos en secuencia y que no se termina hasta no poner todos los productos
    while (
        True
    ):  # Mientras nos de verdadero c.nombre == nombre_cliente, pondremos el nombre del producto, si dejamos vacío se termina en while
        nombre_producto = input("Nombre del producto (deje vacío para finalizar):")
        if not nombre_producto:
            break

        producto = next(
            (p for p in inventario.lista_productos if p.nombre == nombre_producto), None
        )  # en la lista de productos de la clase inventario buscamos los productos que coincidan, sino que no devuelva nada(None)

        if (
            producto
        ):  # Sí producto existe y está en la lista de productos de nuestro inventario, se añade a la lista 'productos'(lista vacía)
            productos.append(producto)
        else:  # Sino nos avisará que no encuentra el producto
            print("Producto no encontrado")

    if productos:  #  Sí hubo agregado de productos en la lista
        venta = Venta(
            cliente, productos
        )  # Instanciamos la clase venta y sus atributos.
        venta.registrar_ventas()  # Con esto registramos las ventas de los clientes y los productos vendidos del inventario
        print("La venta ha sido registrada con éxito")
    else:
        print("No se han registrado productos para la venta")


# ----------------------------------------------------
# Aquí mostramos la informcion en pantalla de todos los datos recopilados
# ----------------------------------------------------
def mostrar_menu():
    print("\n --- Menú de gestión de Patas Felices ---")
    print("1.Registrar Mascota")
    print("2.Registrar Cliente")
    print("3.Registrar Producto")
    print("4.Registrar Venta")
    print("5.Mostar información de Mascota")
    print("6.Mostar información de Clientes")
    print("7.Mostar información de Productos")
    print("8.Generar Alerta de inventario")
    print("9.Salir")


# -------------------------------------------------------
# Aquí definimos la lista de mascotas, clientes e inventario
# -------------------------------------------------------
def main():
    mascotas = []
    clientes = []
    inventario = Inventario()

    while True:
        mostrar_menu()  #
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mascota = (
                registrar_mascota()
            )  # instanciamos en el mismo archivo el método registrar_mascota, donde colocamos los datos de la mascota -- línea 7
            if mascota:  # Sí mascota exíste, entonces:
                mascotas.append(
                    mascota
                )  # En la lista macotas agregamos todos los datos del objeto mascota
                print("Mascota registrada con éxito")

        elif opcion == "2":
            cliente = (
                registrar_cliente()
            )  # instanciamos en el mismo archivo el método registrar_cliente, donde colocamos los datos del cliente -- línea 40
            if cliente:  # Sí cliente exíste, entonces:
                clientes.append(
                    cliente
                )  # En la lista clientes agregamos todos los datos del objeto cliente
                print("Cliente registrado con éxito")

        elif opcion == "3":
            producto = (
                registrar_producto()
            )  # instanciamos en el mismo archivo el método registrar_producto, donde colocamos los datos del producto -- línea 57
            if producto:  # Sí producto exíste, entonces:
                inventario.agregar_producto(
                    producto
                )  # instanciamos el método agregar_producto de la clase inventario, importamos antes el archivo inventario
                print("Producto registrado con éxito")

        elif opcion == "4":
            registrar_ventas(
                clientes, inventario
            )  # instanciamos en el mismo archivo el método registrar_ventas, donde colocamos las ventas de los clientes y el enventario -- línea 70

        elif opcion == "5":
            for (
                mascota
            ) in (
                mascotas
            ):  # hacemos un bucle(que se repita indefinidamente) del objeto mascota en la lista mascotas
                print(
                    mascota.mostrar_informacion()
                )  # y mostar la informacion del objeto mascota en pantalla
                if isinstance(mascota, Perro) or isinstance(
                    mascota, Gato
                ):  # Sí estamos seguros que la instancia mascota es de perro o gato o ambos
                    print(
                        mascota.mostrar_caracteristicas()
                    )  # Mostramos las características  de la mascota que definios solo para Perro y Gato

        elif opcion == "6":
            for (
                cliente
            ) in (
                clientes
            ):  # hacemos un bucle(que se repita indefinidamente) del objeto cliente en la lista clientes
                print(
                    cliente.mostrar_informacion()
                )  # y mostar la informacion del objeto cliente en pantalla

        elif opcion == "7":
            for (
                producto
            ) in (
                inventario.lista_productos
            ):  # hacemos un bucle(que se repita indefinidamente) del objeto producto en la lista inventario que nos mostrará la lista de productos y lo que agregamos con su actualizacion en inventario
                print(
                    producto.mostrar_informacion()
                )  # y mostar la informacion del objeto cliente en pantalla

        elif opcion == "8":
            umbral_minimo = int(
                input("Ingrese el umbral mínimo: ")
            )  # instanciamos el método umbral_minimo, creando el objeto, y que nos den un valor entero(int) en pantalla
            print(
                inventario.generar_alerta(umbral_minimo)
            )  # Y con ese umbral minimo, del objeto inventario y la clase 'umbral_minimo' para que nos de una alerta si un producto está con poco stock

        elif opcion == "9":
            print("Saliendo del sistema ¡GRACIAS POR USAR PATAS FELICES APP!")
            break
        else:
            print("Opción no Válida, intente nuevamente ")


if __name__ == "__main__":
    main()
