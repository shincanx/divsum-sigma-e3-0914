import os,sys
from math import gcd,isqrt,prod
def primes(b):
 s=bytearray(b'\1')*(b+1);s[:2]=b'\0\0'
 for i in range(2,isqrt(b)+1):
  if s[i]:s[i*i::i]=b'\0'*((b-i*i)//i+1)
 return[i for i in range(b+1) if s[i]]
PR=primes(1000);G=prod(PR)
ST=[];prev=1
for b in(400,1200,3000):
 e=1
 for p in primes(b):
  q=p
  while q*p<=b:q*=p
  e*=q
 ST.append(e//prev);prev=e
def prime(n):
 d=n-1;r=(d&-d).bit_length()-1;d>>=r
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  if a%n==0:continue
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(r-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def split(n):
 for base in(2,3) if n>1<<40 else():
  x=base;full=False
  for ratio in ST:
   x=pow(x,ratio,n);g=gcd(x-1,n)
   if 1<g<n:return g
   if g==n:full=True;break
  if not full:break
 y=2;c=1
 while True:
  g=r=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y;q=1;lim=min(128,r-k)
    for _ in range(lim):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=lim
   r<<=1
  if g==n:
   g=1
   while g==1:
    ys=(ys*ys+c)%n;g=gcd(x-ys,n)
   if g==n:c+=1;y=2;continue
  return g
def factor(n,out):
 if n==1:return
 if prime(n):out.append(n);return
 s=isqrt(n)
 if s*s==n:factor(s,out);factor(s,out);return
 d=split(n);factor(d,out);factor(n//d,out)
def sigma(n):
 fl=[];m=n
 if gcd(m,G)>1:
  for p in PR:
   if p*p>m:break
   while m%p==0:fl.append(p);m//=p
   if m==1:break
 if m>1:factor(m,fl)
 fl.sort();res=1;i=0
 while i<len(fl):
  p=fl[i];s=pw=1
  while i<len(fl) and fl[i]==p:pw*=p;s+=pw;i+=1
  res*=s
 return res
def solve(data):
 nums=data[1:1+data[0]] if data else[];cache={};out=[]
 for x in nums:
  if x not in cache:cache[x]=sigma(x)
  out.append(str(cache[x]))
 return'\n'.join(out)+'\n' if out else''
def main():
 ind=os.environ.get('MAKEFUN_INPUT_DIR','/input')
 try:names=[f for f in os.listdir(ind) if f.endswith('.in')]
 except OSError:names=[]
 if names and 'MAKEFUN_OUTPUT_DIR' in os.environ:
  for f in names:
   data=list(map(int,open(os.path.join(ind,f)).read().split()))
   open(os.path.join(os.environ['MAKEFUN_OUTPUT_DIR'],os.path.splitext(os.path.basename(f))[0]+'.out'),'w').write(solve(data))
 else:
  sys.stdout.write(solve(list(map(int,sys.stdin.read().split()))))
if __name__=='__main__':main()
