#GENERATING ALL PALINDROMES OF NUMBERS OF LENGTH LE
Note that there is a limiting value 
        def all_p(le):
          #NittinS Snippets --> https://github.com/clay2113/DSA_templates
            h=(le+1)//2
            pw=10**(h-1)
            mul=10**h if le%2==0 else pw
            ans=[]
            #limit =2*10**8
            for x in range(pw,10*pw):
                y=x//10 if le & 1 else x
                p=x*mul
                while y:
                    p=p*10+y%10
                    y//=10
                #if p>limit:
                    #break
                ans.append(p)
            return ans  

#same thing but from 1-->x palindromes 
        def all_p(x):
            # NittinS Snippets --> https://github.com/clay2113/DSA_templates
            ans =[]
            for le in range(1,len(str(x))+1):
                h=(le+1)//2
                pw=10**(h-1)
                for a in range(pw, 10 * pw):
                    y=a//10 if le&1 else a
                    p=a
                    while y:
                        p=p*10+y%10
                        y //=10
                    if p>x:
                        break
                    ans.append(p)
            return ans  


#CHECKING IF A QUERY IS PALINDROME IN O(1) TIME FROM O(N) PREPROCESSING
class manacher:
    def __init__(self,s):
        n=len(s)
        self.d1=[0]*n
        self.d2=[0]*n
        l,r=0,-1
        for i in range(n):
            k=1 if i>r else min(self.d1[l+r-i],r-i+1)
            while i-k>=0 and i+k<n and s[i-k]==s[i+k]:
                k+=1
            self.d1[i]=k
            if i+k-1>r:
                l=i-k+1
                r=i+k-1
        l,r=0,-1
        for i in range(n):
            k=0 if i>r else min(self.d2[l+r-i+1],r-i+1)
            while i-k-1>=0 and i+k<n and s[i-k-1]==s[i+k]:
                k+=1
            self.d2[i]=k
            if i+k-1>r:
                l=i-k
                r=i+k-1
                    
    def ispal(self,l,r):
        length=r-l+1
        if length&1:
            return self.d1[(l+r)//2]>=length//2+1
        return self.d2[(l+r+1)//2]>=length//2
        
