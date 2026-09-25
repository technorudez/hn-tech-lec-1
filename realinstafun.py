import re
import random
e = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
n = r'^\d{10}$'
ps = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'
nm = r"^[A-Za-z]{3,}(?:[ '-][A-Za-z]+)*$"
dateog = r"\d{2}/\d{2}/\d{4}"

info={
    'users':
    [
        
        {'id':1,'email':'r','pass':'R','name':'Rudra','stat':'approved'},
        {'id':2,'email':'d','pass':'D','name':'Dhruvi','stat':'approved'},
        {'id':3,'email':'hetvi@gmail.com','pass':'Hetvi@11','name':'Hetvi','stat':'approved'},
        {'id':4,'email':'kavya@gmail.com','pass':'Kavya@11','name':'Kavya','stat':'approved'}
    ],
    'admininfo':
    [
        {'ademail':'raghav@gmail.com','adpass':'admin'},
        {'ademail':'rudra@gmail.com','adpass':'admin'}
    ],
    'blockeduser':
    [
        
    ],
    'approveusers':
    [
        
    ],
    'reqS':
    [
        [],[],[],[]
    ],
    'reqA':
    [
        [],[],[],[]
    ]
}
user_id = 5
print('---INSTAGRAM MAI APKA SWAGAT HAI---')

def email(label,key1,key2):
    uu = input(f"enter email of {label} ")
    for i in info[key1]:
        if uu == i[key2]:
            return uu
    else:
        print("wrong email enter again")
        email(label,key1,key2)
            
def passw(key9,keypass):
    pp = input("enter password: ")
    for i in info[key9]:
        if pp == i[keypass]:
            return pp
    else:
        print("wrong password enter again")
        passw(key9,keypass)

def adminkrega():
    def choice1():
        print('\n1. posting approvals  \n2. approval requests \n3. users blocked by admin\n4. Access User info\n5. exit')
        ok = int(input('enter choice: '))
        if ok == 5:
            return
        elif ok == 4:
            user = len(info['users'])
            if user > 0:
                for i in info['users']:
                    for j,k in i.items():
                        print(j,'-',k)
                print('')
                adminkrega()
            else:
                print('User Not Found.')
                adminkrega()
        elif ok==3:
            blocked = len(info['blockeduser'])
            if blocked > 0:
                for j in info['blockeduser']:
                    for m,n in j.items():
                        print(m,'-',n)
            else:
                print('no users blocked.')
                adminkrega()
        elif ok==2:
            for j in info['users']:
                if j['stat']=='pending':
                    print('approvals are' ,j)
                    adminapp=int(input('\n1. approve registration \n2.decline registration'))
                    if adminapp==1:
                        j['stat']='approved'
                        print('reg approved successfully')
                    else:
                        j['stat']='declined'
                        print('user declined')
            else:
                print('no users for approval')
                adminkrega()
    choice1()
    return

def userkrega():
    def choice2():
        print('\n1. Register \n2. Login\n3. Forgot Pass\n4. Exit')
        oo = int(input('enter choice: '))
        if oo == 4:
            return
        elif oo == 1:
            def remail():
                en = input('enter email:')
                if re.match(e, en):
                    print('email vaild')
                    return
                else:
                    print('invalid email ')
                    remail()
            def rpass():
                p = input('enter password: ')
                global p 
                if re.match(ps, p):
                    return
                else:
                    print('pass must contain 8 digits, symbols, and capital letters')      
                    rpass()
            def cpass():
                pc = input('confirm password: ')
                if p == pc:
                    return
                else:
                    print('password doesnt match')
        
    

# while True:
#     print('\n1. Admin \n2. User \n3. Exit')
#     x = int(input('enter choice: '))
#     if x == 3:
#         print("Goodbye!")
#         break

def choose():
    print('\n1. Admin \n2. User \n3. Exit')
    x = int(input('enter choice:'))
    if x == 3:
        print("Goodbye!")
        return
    elif x == 1:
        email('admin','admininfo','ademail')
        passw('admininfo','adpass')
        adminkrega()
    elif x==2:
        
        
    
choose()       