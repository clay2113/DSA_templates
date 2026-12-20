#SUM OF ALL SUBARRAY L,R  WITH I INCLUSIVE IN O(1)  WITH O(N) PREPROCESS
def preprocess(a):
#NittinS Snippets
    n=len(a)
    p=[0]*(n+1)
    q=[0]*(n+1)
    for j,x in enumerate(a):
        p[j+1]=p[j]+x
        q[j+1]=q[j]+j*x
    return p,q

def query(l,r,i,p,q):
#NittinS Snippets
    s1=p[i+1]-p[l]
    w1=q[i+1]-q[l]
    left=(i+1-l)*s1-w1+l*s1

    s2=p[r+1]-p[i]
    w2=q[r+1]-q[i]
    right=(r+1)*s2-w2

    return left+right




#SUM OF ALL SUBARRAY L,R WITH ALL SUBARRAY IN O(1)
def preprocess(a):
#NittinS Snippets
    n=len(a)
    p=[0]*(n+1)
    q=[0]*(n+1)
    z=[0]*(n+1)
    for i,x in enumerate(a):
        p[i+1]=p[i]+x
        q[i+1]=q[i]+i*x
        z[i+1]=z[i]+i*i*x
    return p,q,z

def query(l,r,p,q,z):
#NittinS Snippets
    s=r+1
    x=p[r+1]-p[l]
    y=q[r+1]-q[l]
    v=z[r+1]-z[l]
    return (l*s-l*l)*x+(s+l)*y-v





#SUM OF ALL SUBARRAY L,R WITH ALL SUBARRAY IN O(1) WITH R INCLUSIVE AND L INCLUSIVE 
def preprocess(a):
#NittinS Snippets
    n=len(a)
    p=[0]*(n+1)
    q=[0]*(n+1)
    for i,x in enumerate(a):
        p[i+1]=p[i]+x
        q[i+1]=q[i]+i*x
    return p,q

def query(l,r,p,q):
#NittinS Snippets
    s=p[r+1]-p[l]
    w=q[r+1]-q[l]

    left=(r-l+1)*s-(w-l*s)
    right=(r-l+1)*s-((r+1)*s-w)

    return left,right
