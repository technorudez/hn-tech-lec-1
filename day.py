a=int(input('enter day number:'))
if a==1:
    print('monday')
elif a==2:
    print('tuesday')
elif a==3:
    print('wednesday')
elif a==4:
    print('thursday')
elif a==5:
    print('friday')
elif a==6:
    print('saturday')
elif a==7:
    print('sunday')
    
a=int(input('enter month number:'))
if a==1:
    print('jan')
elif a==2:
    print('feb')
elif a==3:
    print('mar')
elif a==4:
    print('apr')
elif a==5:
    print('may')
elif a==6:
    print('june')
elif a==7:
    print('july')
if a==8:
    print('aug')
elif a==9:
    print('sept')
elif a==10:
    print('oct')
elif a==11:
    print('nov')
elif a==12:
    print('dec')
    
if 11<=a<=12 or 1<=a<=2:
    print('winter')
if 3<=a<=6:
    print('summer')
else:
    print('reny')