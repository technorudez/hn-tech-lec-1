lst = [
    {'id':1,'name':'vijay'},
    {'id':2,'name':'vishal'},
    {'id':3,'name':'virin'}
]
io = ['id','name']
def aaa(x):
    def ppp(s):
        print(lst[x][io[s]])
        s+=1
        if s < 2:
            ppp(s) 
            
    ppp(0)      
    x+=1
    if x < len(lst):
        aaa(x)
        
aaa(0)