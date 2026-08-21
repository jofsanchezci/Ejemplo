def llene(n):
	l=[]
	for i in range(1,n+1):
		l.append(i)
	return l, l[49] 

n=int(input('Ingrese el numero: '))
print('La lista es: ', llene(n))
