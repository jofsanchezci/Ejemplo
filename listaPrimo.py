def primo(n):
	if n<=0:
		return 'ERROR'
	else:
		c=0
		for i in range(1,n+1):
			if n%i==0:
				c+=1
		if c==2:
			return True
		else:
			return False


num=int(input('Ingrese el numero: '))
l=[]
for i in range(1,num+1):
	if primo(i)==True:
		l.append(i)

print(l)