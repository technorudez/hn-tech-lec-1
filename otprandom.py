import random
t= random.randint(0,100)

num=int(input('enter number:'))
b=9998190238
if num==b:
    print(t)
    otp=input('enter otp:')
    if otp.isdigit():
        otp=int(otp)
        if otp==t:
            print('login success')
        else:
            print('invalid otp')
    else:

        print('please enter number only')
else:
    print('invalid number')
    
    

    