a=int(input('enter number1:'))
b=int(input('enter number2:'))
c=int(input('enter number3:'))
if a+b>c and a+c>b and b+c>a:
    print('forms triangle')
else:
    print('not triangle')


if a==b==c:
    print('yes eq')

elif a==b and b==c or a==c and b==c or a==b and a==c:
    print('isosceles')

else:
    print('scalene')    
    
if a==60 and b==60 and c==60:
    print('eq t')
elif a==b and b==c or a==c and b==c or a==b and a==c:
    print('iso t')
else:
    print('scalene')