a=input('enter bike price')

if a.isdigit():
    a=int(a)
    tax= (a*18)/100
    total= a + tax
    print(a, 'is the original amount')    #/n for next line
    print(tax, 'is the tax')
    print(total, 'is the total amount')
    