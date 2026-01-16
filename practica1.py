a = input("entre el numero a sumar")
b = int(input("entre el numero de veces "))
tem= ""
r=0
while b > 0:
    b-=1
    r+=int(a)
    tem+=str(r)+("+")
print(tem)