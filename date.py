a=int(input('enter date:'))
b=int(input('enter month number:'))
if b==1 or b==3 or b==5 or b==7 or b==8 or b==12 or b==10 and 1<=a<=31:
    print('date is valid')
elif b==4 or b==6 or b==9 or b==11 and 1<=a<=30:
    print('date is valid') 
elif b==2 and 1<=a<=28:    
    print('date is valid')
else:
    print('date invalid')