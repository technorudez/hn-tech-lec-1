import re

nmreg = '^[A-Za-z ]{3,}$'
nmmreg = '^[0-9]{10}$'
emreg = '^[A-Za-z0-9._%+-]{3,}@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

#  dictionaries 
info = {
    'admin': [
        {'ademail': 'rude@gmail.com', 'adminpass': 'rude'},
        {'ademail': 'boss@gmail.com', 'adminpass': 'boss123'}
    ],
    'customer': [
        {'cusemail': 'vijugod@gmail.com', 'cuspass': 'viju'},
        {'cusemail': 'alex@gmail.com', 'cuspass': 'alexpass'}
    ],
    'products': ['mobiles','TV','refrigerator','washingmachine'],
    'orders':[]    
}
def login(label, keyrole, keyE, keyP):
    while True:
        oo = input(f"Enter email of {label}: ")
        for i in info[keyrole]:
            if oo == i[keyE]:          
                while True:
                    xx = input("Enter password: ")
                    if xx == i[keyP]:
                        print('Login success')  
                        return oo,xx
                    else:
                        print("Please enter correct password")
                break # Breaks the outer user loop once email is found and verified
        else:
            # Runs only if the for loop finishes without finding the email
            print("Please enter valid email")
def main():
    uss = input("Enter role\n1. admin\n2. customer\n3. exit\nChoice: ")
    if uss == '3':
        return
    elif uss == '2':
        login('customer', 'customer', 'cusemail', 'cuspass')
        x = input("1. Insert order\n2. View order\n3. Delete order\n4. Update order\nChoice: ")
        if x == '2':
            print(info['products'])
            ruu=input()
            
            
    elif uss == '1':
        login('admin', 'admin', 'ademail', 'adminpass')
        x = input("1. Insert product\n2. View product\n3. Delete product\n4. Update product\nChoice: ")
        if x == '1':
            print("2")
    main()
main()

