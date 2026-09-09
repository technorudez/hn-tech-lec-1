a= 20
b= 14
c= 18
d=15
x=b
if b> x:
    b=x
if c> x:
    c=x
if a> x:
     a=x
print(x)

smallest= a
if b< smallest:
    smallest=b
if c< smallest:
    smallest=c
if d< smallest:
    smallest=d
print(smallest)


a=160
b=201
c=150
if a>b and a>c:
    print(a, 'is biggest number') # 2 word ko concate kiya comma lagake arguement passkiya
elif b>c:
    print(b, 'is biggest number')
else:
    print(c, 'is biggest number')
    







a=input('enter name')
b=input('enter father name')
print('my name is', a, '. and my father name is', b, '.' )
#or
print(f'my name is {a} . and my father name is {b}.')
