from math import comb, sqrt, pi, atan
from fractions import Fraction as Fr
import itertools, random
def vec(k,i,n):
    v=[0]*n
    for j in range(k+1): v[i+j]=(-1)**(k-j)*comb(k,j)
    return v
def dot(a,b): return sum(x*y for x,y in zip(a,b))
for n in (10,30,80):
    N=n-1
    bN2=comb(2*N,N)
    def F(d,i):
        k=N-d; s=(-1)**(k+i); return [Fr(s*2**d*c) for c in vec(k,i,n)]
    A=F(0,0); Q=[(a-2*b+c)/4 for a,b,c in zip(F(2,0),F(2,1),F(2,2))]; H=[(b-a)/2 for a,b in zip(F(1,0),F(1,1))]
    cov=lambda x,y: dot(x,y)/bN2
    print(n,'VarA',cov(A,A),'Cov(A,Q)',cov(A,Q),'pred',Fr(-1,2*N-1),'Cov(H,Q)',cov(H,Q),'VarQ',cov(Q,Q),'pred',Fr(3,(2*N-1)*(2*N-3)),
          'cond var nQ',float(n*n*(cov(Q,Q)-cov(A,Q)**2/cov(A,A))))
def classify(x):
    rows=[];r=list(x)
    while len(r)>1:
        r=[b-a for a,b in zip(r,r[1:])]; rows.append(r)
    apex=abs(rows[-1][0]); pen=max(map(abs,rows[-2])); rival=max(max(map(abs,r)) for r in rows[:-1])
    return (apex>rival, apex==rival, apex<rival, pen<=apex<rival)
for n in range(3,9):
    c=[0]*4
    for p in itertools.permutations(range(1,n+1)):
        for i,v in enumerate(classify(p)): c[i]+=v
    print('n',n,c)
rng=random.Random(7)
for n in (50,200):
    T=20000 if n==50 else 6000; lose=0; pen=0
    for _ in range(T):
        x=[rng.gauss(0,1) for _ in range(n)]
        e,t,b,d=classify(x); lose+=b
    print('gauss n',n,'p_n MC',lose/T,'+-',sqrt(lose/T/T),' arctan term',2/pi*atan(1/sqrt(2*n-3)),' sqrt2/(pi sqrt n)',sqrt(2)/(pi*sqrt(n)))
