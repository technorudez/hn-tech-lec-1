import re

numreg = r'^\d{10}$'
pswreg = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'
nmreg = r"^[A-Za-z]{3,}(?:[ '-][A-Za-z]+)*$"

lst = []
dd = ['name','number','password']

def check(lab,reg):
    ne = input(f'Enter {lab}:')
    if not re.match(reg,ne):
        print('not matched.')
        ne = check(lab,reg)
    return ne

def view(x):
    def pqr(o):
        lst[x][dd[o]]
        o+=1
        if o < len(dd):
            pqr(o)
    # dd = lst[x].keys()
    pqr(0)
    x+=1
    if(x < len(lst)):
        view(x)
    
def add():
    name = check('Name:',nmreg)
    number = check('Number:',numreg)
    password = check('Password:',pswreg)
    lst.append({'name':name,'number':number,'password':password})
    print('addded..')
    
def main():
    ch = input('1.Add\n2.View\nExit')
    if ch == '1':
        add()
    elif ch == '2':
        view(0)
    elif ch == '3':
        return
    else:
        print('wrong input.')
    
    main()

main()