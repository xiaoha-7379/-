n=int(input())
aa=1
pp=[]

def ii(s,l):
    if len(l)==n:
        print(' '.join(map(str,l)))
        return
    used=set(l)
    for op in range(1,n+1):
        if op not in used:
            ii(s+1,l+[op])
for i in range(1,n+1):
    aa=aa*i
ii(2,pp)
