#listas
mis_frutas = ['manzana', 'uva', 'fresa'] 
print(mis_frutas)
mis_frutas[2]='mango'
print(mis_frutas)
mis_frutas.append('naranja')
print(mis_frutas)
mis_frutas.remove('uva')
print(mis_frutas)
mis_frutas.pop()
print(mis_frutas)

#TUPLA
equipaje = ('calcetínes', 'zapatos', 'pantalónes', 'playeras', 'zapatos')
print(equipaje)
cantidad_zapatos = equipaje.count('zapatos')
print(cantidad_zapatos)

primero_zapatos = equipaje.index('calcetínes')
print(primero_zapatos)

for prenda in equipaje:
    print(prenda)

#conjuntos SET
invitados = {'Luis', 'Pepe', 'Paco', 'Fernando' , 'Luis'}
print(invitados)

for invitado in invitados:
    print(f' el nombre del invitado {invitado} ')

invitados.add('Carlos')
print(invitados)

invitados.remove('Luis')
print(invitados)

invitados.discard('Pepe')
print(invitados)

invitado = invitados.pop()
print(invitado)
print(invitados)

#Diccionario
contactos = { 'Luis': "56789",
             'Pepe': '63215', 
            'Paco': '75312' }
print(contactos)

print(contactos['Luis'])

informacion_pepe = contactos.get('Pepe')
print(informacion_pepe)

claves_nombre = contactos.keys()
print(claves_nombre)

valor_telefono = contactos.values()
print(valor_telefono)

contactos.update({'Pepe': '12345'})
print(contactos)

contactos['Paco'] = '9621'
print(contactos)

for clave, valor in contactos.items():
    print(f'Nombre: {clave} Teléfono : {valor}')

#Matrices
clientes = [
    ['Juan', 'Perez', 'juan@gmail.com'],
    ['Luis' , 'Bante', 'luisbante@gmail.com']
]
print(clientes[1])
print(clientes[0][1])
print(clientes[1][1])




