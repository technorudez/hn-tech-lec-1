import re 
import random 

e = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$' 
n = r'^\d{10}$' 
ps = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$' 
nm = r"^[A-Za-z]{3,}(?:[ '-][A-Za-z]+)*$" 
dateog = r"\d{2}/\d{2}/\d{4}" 

id = [1,2,3,4] 
email = ['1','2','hetvi@gmail.com','kavya@gmail.com'] 
userpass = ['1','2','Hetvi@11','Kavya@11'] 
name = ['Rudra','Dhruvi','Hetvi','Kavya'] 
status=['approved','approved','approved','approved'] 

reqS = [[],[],[],[]] 
reqA = [[],[],[],[]] 
bbb = [0,0,0,0] 
user_id = 5 

print('---INSTAGRAM MAI APKA SWAGAT HAI---') 
adminname = ["raghav", "rudra"] 
password = ["Admin", "Admin"] 

while True: 
    print('\n1. Admin \n2. User \n3. Exit') 
    x = int(input('enter choice: ')) 
    if x == 3: 
        print("Goodbye!") 
        break 
    elif x == 1: 
        uu = input("enter admin name: ") 
        admin_found = False 
        for i in range(2): 
            if uu == adminname[i]: 
                admin_found = True 
                pp = input("enter password: ") 
                if pp == password[i]: 
                    while True: 
                        print('\n1. posting approvals \n2. approval requests \n3. users blocked by admin\n4. Access User info\n5. exit') 
                        ok = int(input('enter choice: ')) 
                        if ok == 5: 
                            break 
                        elif ok == 4: 
                            ID = len(id) 
                            if ID > 0: 
                                for j in range(ID): 
                                    print(id[j], ' - ', name[j], ' - ', email[j], ' - ', userpass[j]) 
                            else: 
                                print('User Not Found.') 
                        elif ok==3: 
                            blockedusers=[] 
                            ID = len(id) 
                            if ID > 0: 
                                for j in range(ID): 
                                    print('blocked user',id[j], ' - ', name[j], ' - ', email[j], ' - ', userpass[j]) 
                            else: 
                                print('User Not Found.') 
                        elif ok==2: 
                            approval=[] 
                            ID = len(id) 
                            if ID > 0: 
                                for j in range(ID): 
                                    print('approval' ,id[j], ' - ', name[j], ' - ', email[j], ' - ', userpass[j],'-',status[j]) 
                                adminapp=int(input('\n1. approve registration \n2.decline registration')) 
                                if adminapp==1: 
                                    status[j]='approved' 
                                    print('reg approved successfully') 
                                else: 
                                    status[j]='declined' 
                                    print('user declined') 
                            else: 
                                print('User Not Found.') 
                        else: 
                            for j in range(ID): 
                                print(id[j], ' - ', name[j], ' - ', email[j], ' - ', userpass[j],'-',status[j]) 
                            ban=input('enter user id') 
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
                    en = input('enter email : ') 
                    if re.match(e, en): 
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
                        id.append(user_id) 
                        user_id += 1 
                        name.append(name1) 
                        email.append(en) 
                        userpass.append(p) 
                        status.append('pending') 
                        reqS.append([]) # Added to prevent index error on new users
                        reqA.append([]) # Added to prevent index error on new users
                        print('details recorded successfully') 
                        print('account created successfully') 
                        break 
                    else: 
                        attempt = attempt - 1 
                        print('Invalid OTP. You have', attempt, 'attempts left') 
            elif oo == 2: 
                em = input('enter email: ') 
                ID = len(id) 
                email_found = False
                for i in range(ID): 
                    log=4 
                    if em == email[i] : 
                        email_found = True
                        if status[i]=='approved': 
                            print('user approved') 
                            while log > 0: 
                                pss = input('enter password: ') 
                                if pss == userpass[i]: 
                                    print("login success") 
                                    print('dont forget you are id no',id[i]) 
                                    while True: 
                                        print("\n1.Send Request \n2. accept request\n3. New Post\n4. Exit") 
                                        css = int(input("enter choice: ")) 
                                        if css == 4: 
                                            break 
                                        elif css == 1: 
                                            ID = len(id) 
                                            for j in range(ID): 
                                                if j!=i: 
                                                    print( id[j], " - ", name[j] ) 
                                                    print("Send req to ID no", id[j]) 
                                            
                                            send=int(input('enter id choice to send request: ')) 
                                            
                                            
                                            userchoose = -1
                                            for j in range(ID):
                                                if id[j] == send:
                                                    userchoose = j
                                                    break
                                            
                                            if userchoose != -1 and userchoose != i:
                                                reqS[i].append(send)          
                                                reqA[userchoose].append(id[i]) 
                                                print('req sent to id no', send) 
                                            else:
                                                print("Invalid ID selection!")
                                                
                                        elif css == 2: 
                                            print("Accept request feature selected") 
                                            if len(reqA[i]) > 0: 
                                                print('Pending requests received from user IDs:', reqA[i])
                                                
                                            else:
                                                print('No pending requests.')
                                        elif css == 3: 
                                            print("New post feature selected") 
                                            break 
                                    break 
                                else: 
                                    print('invalid pass') 
                                    log = log - 1 
                                    print('you have', log, 'attempts left') 
                                    if log==0: 
                                        print('you have been blocked by the admin') 
                                        blockedusers=[] 
                                        blockedusers.append(id[i]) 
                                        blockedusers.append(name[i]) 
                                        blockedusers.append(email[i]) 
                                        blockedusers.append(userpass[i]) 
                        else: 
                            print('status pending, wait until admin approves') 
                if not email_found:
                    print('no email found')

