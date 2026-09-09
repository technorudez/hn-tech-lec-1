import re
import random
e = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
n = r'^\d{10}$'
ps = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'
nm = r"^[A-Za-z]{3,}(?:[ '-][A-Za-z]+)*$"
user_id=1
rest=[
    #table info
    [
    [2,"table for 2 person",3],
    [3,"table for 3 person",3],
    [4,"table for 4 person",5],
    [5,"table for 5 person",2],
    [6,"table for 6 person",5],
    [8,"table for 8 person",2],
    [10,"table for 10 person",2]
    ],
    #user info
    [
        
    ]
]

print("----- WELCOME TO KOMO'S RESTAURANT----- ")


while True:
    rr=int(input("enter choice:\n1. register an account in our restaurant\n2. login"))
    if rr==1:
        while True:
            en = input('enter email:')
            if re.match(e, en):
                print('email vaild')
                break
            else:
                print('invalid email ')
        while True:
            p = input('enter password: ')
            if re.match(ps, p):
                break
            else:
                print('pass must contain 8 digits, symbols, and capital letters')      
        while True:
            pc = input('confirm password: ')
            if p == pc:
                break
            else:
                print('password doesnt match')
        while True:
            name1 = input('enter name: ')
            if re.match(nm, name1):
                break
            else:
                print('enter valid name')
        t = str(random.randint(1000, 9999))
        print('generated otp:', t)
        attempt = 5
        while attempt > 0:
            otp = input('enter otp: ')
            if otp == t:
                print('account created successfully')
                rest[1].append([user_id,en,pc])
                break
            else:
                attempt = attempt - 1
                print('Invalid OTP. You have', attempt, 'attempts left')
        
    elif rr==2:
        for i in range(len(rest[1])):
            while True:
                logem = input('enter email:')
                if logem==rest[1][i][1]:
                    print('email vaild')
                    break
                else:
                    print('invalid email ')
            while True:
                logpass = input('enter password: ')
                if logpass==rest[1][i][2]:
                    print("password correct, you can now proceed")
                    break
                else:
                    print('pass must contain 8 digits, symbols, and capital letters') 
        while True:
            book=int(input("how many person do you want to arrange table for"))
            for i in range(len(rest[0])):
                if book in rest[0][i]:
                    print("table successfully booked for", book,"person")
                    break
                
            else:
                print("no tables available for", book,"persons")
            break    
            
               
                         
    
            
            
        
    
    