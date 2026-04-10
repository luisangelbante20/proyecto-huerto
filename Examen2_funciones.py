def mezclar_ingredientes():
    ingredientes= ['azúcar', 'harina', 'leche']
    print(f"Mezclando {ingredientes} ")

mezclar_ingredientes()

def mezclar_ingrediente(ingrediente):
    print(f"Mezclando {ingrediente} ")

mezclar_ingrediente('azúcar')
mezclar_ingrediente('harina')


def mezclar_ingredientes(ingrediente_1 , ingrediente_2 , ingrediente_3):
    print(f"Mezclando  ingredientes: {ingrediente_1,ingrediente_2, ingrediente_3}")

mezclar_ingredientes('azúcar', 'harina', 'leche')

 #Función con argumentos arbitrarios

def mezclar_ingredientes(*ingrediente):
    print(f"Mezclando  ingrediente: {ingrediente[0]}")
    print(f"Mezclando  ingrediente: {ingrediente[1]}")
    print(f"Mezclando  ingrediente: {ingrediente[2]}")

mezclar_ingredientes('azúcar', 'harina', 'leche')

# Funciones con argumentos con palabras clave
def hacer_pedido(tipo_de_pastel , notas_adicionales):
    print(f"Pedidos tipo: {tipo_de_pastel}, Notas adicionales: {notas_adicionales}")

hacer_pedido(tipo_de_pastel = 'chocolate', notas_adicionales = 'Chispas de colores')

hacer_pedido('vainilla', 'mango')

# Valor de Parámetro predeterminado

def hacer_pedido(tipo_de_pastel = "fresa", cantidad_de_porciones = 5):
    print(f"Pedidos tipo: {tipo_de_pastel}, NCatidad de porciones: {cantidad_de_porciones}")

hacer_pedido('vainilla', 10)
hacer_pedido()
hacer_pedido(tipo_de_pastel = 'chocolate')
hacer_pedido(cantidad_de_porciones = 10)


def hacer_pedido(ingredientes):
    for ingrediente in ingredientes:
        print(f'Mezclando el ingrediente: {ingrediente}')

ingredientes = ['azúcar', 'harina', 'leche', 'huevos']
hacer_pedido(ingredientes)


def suma_de_dos_numeros(a , b):
    resultado = a+b
    return resultado

r=suma_de_dos_numeros(5,2)
print(r)







