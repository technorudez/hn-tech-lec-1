import re
import random
e = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
n = r'^\d{10}$'
ps = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'
nm = r"^[A-Za-z]{3,}(?:[ '-][A-Za-z]+)*$"
dateog = r"\d{2}/\d{2}/\d{4}"
# def login(label,key1,key2,key3):
#     uu = input(f"enter email of {label} ")
#     for i in info[key1]:
#         if uu == i[key2]:
            # pp = input("enter password: ")
            # if pp == i[key3]:
                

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
while True:
    print('\n1. Admin \n2. User \n3. Exit')
    x = int(input('enter choice: '))
    if x == 3:
        print("Goodbye!")
        break
    elif x == 1:
        uu = input("enter admin name: ")
        admin_found = False
        for i in info['admininfo']:
            if uu == i['ademail']:
                admin_found = True
                pp = input("enter password: ")
                if pp == i['adpass']:
                    while True:
                        print('\n1. posting approvals  \n2. approval requests \n3. users blocked by admin\n4. Access User info\n5. exit')
                        ok = int(input('enter choice: '))
                        if ok == 5:
                            break
                        elif ok == 4:
                            user = len(info['users'])
                            if user > 0:
                                for i in info['users']:
                                    for j,k in i.items():
                                        print(j,'-',k)
                                print('')
                            else:
                                print('User Not Found.')
                        elif ok==3:
                            blocked = len(info['blockeduser'])
                            if blocked > 0:
                                for j in info['blockeduser']:
                                    for m,n in j.items():
                                        print(m,'-',n)
                            else:
                                print('no users blocked.')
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
                        # else:
                        #     for j in range(ID):
                        #         print(id[j], ' - ', name[j], ' - ', email[j], ' - ', userpass[j],'-',status[j])
                        #         ban=input('enter user id')                       
                else:
                    print("invalid password")
                break
        if not admin_found:
            print("invalid admin name")
    elif x == 2:
        while True:
            print('\n1. Register \n2. Login\n3. Forgot Pass\n4. Exit')
            oo = int(input('enter choice: '))
            if oo == 4:
                break
            elif oo == 1:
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
                        reg={'id':user_id,'email':en,'pass':pc,'name':name1,'stat':'pending'}
                        reqSmaate=[]
                        user_id += 1
                        info['users'].append(reg)
                        info['approveusers'].append(reg)
                        info['reqS'].append(reqSmaate)
                        info['reqA'].append(reqSmaate)
                        print('details recorded successfully')
                        print('account created successfully')
                        print('wait until admin approves')
                        break
                    else:
                        attempt = attempt - 1
                        print('Invalid OTP. You have', attempt, 'attempts left')
                        #timing wala baaki hai if attempt khatm
            elif oo == 2:
                em = input('enter email: ')
                x=-1
                for i in info['users']:
                    log=4
                    x=x+1
                    if em == i['email'] :
                        if i['stat']=='approved':
                            print('user approved')
                            while log > 0:
                                pss = input('enter password: ')
                                if pss == i['pass']:
                                    print("login success")
                                    print('dont forget you are id no',i['id'])
                                    while True:
                                        print("\n1.Send Request \n2. accept request\n3. exit")
                                        css = int(input("enter choice: "))
                                        if css == 4:
                                            break
                                        elif css == 1:
                                            for j in info['users']:
                                                if j!=i:
                                                    print(j)
                                                    print("Send req to ID no", j['id'])
                                            else:
                                                print('you are id no.',i['id'])
                                            send=int(input('enter choice'))
                                            if send!=i:    
                                                l={i['id'],i['name']}#id and name of 1
                                                info['reqS'][i].append([send,0])#2 ka info 1 ke reqS mai dala
                                                info['reqA'][send-1].append([l,0])#1 ka info reqA ke 2 mai dala
                                            print('req sent to id no', send)   
                                        #now mera send-1 index 2 hai or i 1 hai to manage                                     
                                        elif css == 2:
                                            print("Accept request feature selected")   #ab 2 ne login kiya
                                            if len(info['reqA'][i])>0:
                                                print('req sent by',info['reqA'][i])
                                                g=int(input('want to accept?1.yes 2.no'))
                                                if g==1:
                                                    print('req accepted, you are now friends')
                                                    info['reqA'][send-1].append([l,1])#1 ka data 2 mai append kiya
                                                    info['reqS'][i].append([send,1])
                                                else:
                                                    print('request declined')
                                            else:
                                                print('No pending requests.')
                                    break#dont confuse this is pele ka break
                                else:
                                    print('invalid pass')
                                    log = log - 1
                                    print('you have', log, 'attempts left')
                                if log==0:
                                    print('you have been blocked by the admin')
                                    info['blockeduser'].append(i)
                        else:
                            print('status pending, wait until admin approves')          
            else:
                print('no email found')
                
                    