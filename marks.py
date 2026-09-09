a=int(input('enter marks maths:'))
b=int(input('enter marks physics:'))
c=int(input('enter  marks chem:'))
d=int(input('enter marks eng:'))
largest=d
if b> largest:
    largest=b
if c> largest:
    largest=c
if a> largest:
     largest=a
print(largest)

p=float((a+b+c+d)/400*100)
if p>90:
    print('A1 and excellent')
elif 80<p<90:
    print('A2 and very good')
elif 70<p<80:
    print('B1 and good')
elif 60<p<70:
    print('B2 and average')
if 33<p<60:
    print('C and need improvement')
if 0<p<33:
    print('D and fail')
if p>33:
    print('student eligible for promotion')

