a=int(input('enter amount:'))
if 0<=a<=1000:
    print('no discount')
if 1000<a<=3000:
    print('5 per discount')
    b=a*95/100
    print(b)
if a>3000:
    print('10 per discount')
    c=a*90/100
    print(c)