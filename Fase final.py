# Matriz:
# Lista de productos con su nombre, precio y categoría
producto = [["salchipapa", 15000, "comida rapida", 1], 
            ["hamburguesa", 18000, "comida rapida", 2], 
            ["Lasaña", 25000, "italiano", 3],
            ["Ravioli", 20000, "italiano", 4],
            ["Tiramisu", 10000, "Postre", 5],
            ["Flan", 8000, "Postre", 6]]

# Grupo en descuento
descuento = ["comida rapida", 0.15]

# Activador programa
activador = True

# Listas para acumular pedidos por categoría
pedidos_comida_rapida = []
pedidos_italiano = []
pedidos_postre = []

# Inicio programa

print("Programa de registro de pedidos:")
contador = 0
for a in producto:
    contador = contador + 1
    print(f'{contador}. {a[0]}, Precio: {a[1]}, Categoria: {a[2]}')

while activador == True:
    try:
        pedido = int(input("Ingrese el producto que desea pedir:"))
    except ValueError:
        print("Debe ingresar un número válido.")
        continue

    if 1 <= pedido <= len(producto):
        pedido = producto[pedido - 1]
    else:
        print("Inexistente:")
        continue

    categoria = pedido[2].lower()

    if categoria == "comida rapida":
        pedidos_comida_rapida.append(pedido[1])
    elif categoria == "italiano":
        pedidos_italiano.append(pedido[1])
    elif categoria == "postre":
        pedidos_postre.append(pedido[1])
    else:
        print("Categoría no válida.")

    continuar = input("\n1. Agregar otro producto\n2. Generar pedido\n3. Salir: ")

    if continuar == "1":
        continue
    elif continuar == "2":
        total = sum(pedidos_comida_rapida) + sum(pedidos_italiano) + sum(pedidos_postre)

        if total >= 50000:
            descontar = sum(pedidos_comida_rapida) * descuento[1]

        print("\nGenerando pedido...")
        print(f"Comida rapida: {pedidos_comida_rapida}")
        print(f"Italiano: {pedidos_italiano}")
        print(f"Postre: {pedidos_postre}")
        print(f"descuentos: {descontar}")
        print(f"\nTotal a pagar: {total - descontar}\n")
        activador = False
        break
    elif continuar == "3":
        activador = False
        break
    else:
        print("Opción no válida, saliendo del programa.")
        activador = False
        break



    
    