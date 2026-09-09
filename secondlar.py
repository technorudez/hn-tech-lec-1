a=175
b=150
c=200

largest=a
secondl= 0
if b>largest:
    secondl=largest
    largest=b
elif b>secondl and largest!=b:
    secondl=b
if largest <c:
    secondl=largest
    largest=c
elif secondl<c and largest!=c:
    sec=c
print(secondl)
    

    

    

    
    

