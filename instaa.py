data = [
    [
        [1,'r','R','Rudra','approved'],
        [2,'d','D','Dhruvi','approved'],
        [3,'hetvi@gmail.com','Hetvi@11','Hetvi','approved'],
        [4,'kavya@gmail.com','Kavya@11','Kavya','approved']
    ],
    #reqS
    [
        [],[],[],[]
    ],
    #reqA 
    [
        [],[],[],[]
    ]   
]



while True:
    use = input('Enter Name:')
    ps = input('Enter password:')
    for i in range(len(data[0])):
        if data[0][i][1] == use and data[0][i][2] == ps:
            while True:
                jj = input('1.req send \n2.show req\n3.see fried')
                if jj == '1':
                    for j in data[0]:
                        print(j)
                    kk = int(input('id snd:'))
                    data[1][i].append(kk)
                    data[2][kk-1].append([data[0][i][0],0])
                elif jj == '2':    
                    print(data[2][i])
                elif jj == '3':
                    break
            break
    
             
             