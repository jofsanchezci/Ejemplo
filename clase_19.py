#Suma desde 1 hasta n

def suma1(n):
	count=0
	for i in range(1,n+1):
		count+=i

	return count

def suma2(n):
	resul=0
	c=0
	while c<=n:
		resul+=c 
		c+=1
	return resul

num=int(input('Ingrese el numero: '))
print('La suma es: ', suma1(100))
print('La suma 2 es: ', suma2(100))