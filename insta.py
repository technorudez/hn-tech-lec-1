import re
import random
e= r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
n= r'^\d{10}$'
s = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'
dateog = r"\d{2}/\d{2}/\d{4}"

t= random.randint(1000,9999)

fla=False


print('---INSTAGRAM MAI APKA SWAGAT HAI---')
while True:
    print('1. Create new account \n2. Login \n3.Forgot password \n 4. exit')

    x=int(input('enter choice:'))
    if x==4:
        break
    elif x==1:
        while True:
            en=input('enter email or enter number:')
            if re.match(e, en ) or re.match(n,en) :
                break
            else:
                print('invalid email or number')
        
        while True:        
            p=input('enter password:')
            if re.match(s,p):
                break
            else:
                print('pass must contain 8 digits, symbols, and capital letters')
        while True:
            pc=input('confirm password:')
            if p==pc:
                break
            else:
                print('password doesnt match')
        
        name=input('enter first name:')
        name2=input('enter last name:')
        while True:
            date=input('enter birth date in format DD/MM/YYYY:')
            if re.match(dateog,date):
                break
            else:
                print('enter birth date in given format only')
            
    
        username=input('enter your username:')
        print('details recorded successfully')
        print('account created successfully')
        fla=True
        break
    
    elif x==2:
        q='mailtorudrakhatri@gmail.com'
        w='9998190238'
        l='Rudez!88'
            
        while True:
            z=input('enter email or number')
            if q==z or w==z:
                break
            else:
                print('email or number doesnt match')

        
        while True:
            o=input('enter password')
            if o==l:
                print('login success')
                fla=True
                break
            else:
                print('invalid password')
        break        
                        
    elif x==3:
        q='mailtorudrakhatri@gmail.com'
        w='9998190238'
        while True:
            forgE=input('enter your email or number')
            if forgE==q or forgE==w:
                break
            else:
                print('invalid number or email')
        t= random.randint(1000,9999)
        print(t)
        while True:
            otp=input('enter otp:')
        
            if otp.isdigit():
                otp=int(otp)
                break
            else:
                print('please enter number only')
        while True:        
            if otp==t:
                print('otp verified')
                break
            else:
                print('invalid otp')
        while True:
                newP=input('enter new password')
                cnewP=input('confirm new password')
                if re.match(s,newP):
                    break
                else:
                    print('pass must contain 8 digits, symbols, and capital letters')
        while True:
                l='Rudez!88'
                if newP==cnewP and newP!=l:
                    print('password reset success')
                    fla=True
                    break
                else:
                    print('password doesnt match')
        break   
        
    else:
        print('enter valid choice only')
        
        
if fla:
    print('Welcome to the main page')
    while True:
        print('1. home \n2. reels \n3.messeges \n 4. Search \n 5. your profile \n 6. Exit')
        h=int(input('enter choice'))
        if h==6:
            break
        elif h==1:
            while True:
                print('1.your story \n 2. others story \n 3. post \n 4. exit')
                g=int(input('Enter choice'))
                if g==4:
                    break
                elif g==1:
                    print('Create \n boomerang \n layout \n effects')
                    break
                elif g==2:
                    print('1. View Dhruvis story \n 2. View Hetvis story \n 3. View Rudras story')
                    break
                elif g==3:
                    print('dhruvis post\n 1.like\n2. comment\n 3. share \n\nhetvispost \n1.like\n2. comment\n3.share')
                    break
                                                    
            
        
            
                
            
            

            
        

                
            
            
            
