unit=input('enter unit price')

if unit.isdigit():
    unit=int(unit)
    if unit <= 100:
        bill= unit*5
    elif unit<= 200:
        bill = 500 + (unit-100)*7
    else:
        bill= 1200 + (unit-200)*10
        
else: 
    print('please enter only number')
print(bill, 'is your total bill')

    
    