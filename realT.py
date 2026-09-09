import re
nmreg='^[a-zA-Z]{3,}$'
numreg='^[6-9]\d{9}$'#regex is only in string
emreg=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
id=[1,2,3]
name=['vijay','raam','mohan']
number=[8888888888,9999999999,8787878787]
email=['vijay@gmail.com','raam@gmail.com','mohan@gmail.com']

for i in range(3):
    print(id[i],'-', name[i],'-',number[i],'-', email[i])

while True:
    nm=input('enter full name')
    if re.match(nmreg,nm):
        break
    else:
        print('enter valid name')


while True:  
    num=input('enter mob no.')
    if re.match(numreg,num):#re.match is only with string
        num=int(num)
        flag=True
        for i in range(3):
            if number[i]==num:
                print('number already exist')
                flag=False
                break
        if(flag):
            break
    else:
        print('enter valid number')
        
    
        
    
        
while True:
    em=input('enter email')
    if re.match(emreg,em):
        for i in range(i):
            if email[i]==em:
                print('email already exist')
                break
        break
    else:
        print('enter valid email')
    
# user_id=4
