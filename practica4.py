lista1 = []
i = 0
while i < 20:
   numadd = input(f"Ingrese el número {i+1}: ")
   if numadd.strip() == '':
        print("Error: No dejes espacios en blanco.")
        continue
   lista1.append(numadd)
   i+=1
   
lista1.sort()
print(lista1)
repetidos = []
repetidosAUX = []
pares = []
impares = []
for i in range(len(lista1)):
    if lista1.count(lista1[i]) > 1 and lista1[i] not in repetidos:
        repetidos.append(lista1[i])
        repetidosAUX.append(f"El número {lista1[i]} se repite {lista1.count(lista1[i])} veces")
    if int(lista1[i]) % 2 == 0 and lista1[i] not in pares:
        pares.append(lista1[i])
    elif int(lista1[i]) % 2 != 0 and lista1[i] not in impares:
        impares.append(lista1[i])

print(repetidosAUX)
print(len(pares))
print(len(impares))

