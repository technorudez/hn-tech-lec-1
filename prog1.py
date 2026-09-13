a = ['vijay','raam','shyam','mohan']
# k = 0
# def ab():
#     global k
#     print(a[k])
#     k+=1
#     if k < 4:
#         ab()
# ab()

# def ab(k):
#     print(a[k])
#     k+=1
#     if k < 4:
#         ab(k)
    
# ab(0)

k = 0
def ab():
    global k
    print(a[k])
    k+=1
    if k < 4:
        ab()
ab()
