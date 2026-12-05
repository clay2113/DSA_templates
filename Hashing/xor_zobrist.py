#HASH FUNCTION GENERATOR FOR THE XOR/SUM 
#use this for checking similarity in sets --> hash xor   or   simlarity in multisets (sets with duplicates)--> hash sum 
        MASK=(1<<64)-1
        def splitmix64(x):
            x=(x+0x9e3779b97f4a7c15)&MASK
            x=(x^(x>>30))*0xbf58476d1ce4e5b9&MASK
            x=(x^(x>>27))*0x94d049bb133111eb&MASK
            x^=x>>31
            return x&MASK
        s1=123456789
        s2=987654321
        def H1(x):
            return splitmix64(x+s1)
        def H2(x):
            return splitmix64(x+s2)



class OrderIndependentHash:
    #NittinS Snippets
    MASK=(1<<64)-1

    def splitmix64(self,x):
        x&=self.MASK
        x=(x+0x9e3779b97f4a7c15)&self.MASK
        x=(x^(x>>30))*0xbf58476d1ce4e5b9&self.MASK
        x=(x^(x>>27))*0x94d049bb133111eb&self.MASK
        return (x^(x>>31))&self.MASK

    def __init__(self):
        self.h=0

    def add(self,x):
        self.h=(self.h+self.splitmix64(x))&self.MASK

    def remove(self,x):
        self.h=(self.h-self.splitmix64(x))&self.MASK

    def hash(self):
        return self.h



class OrderIndependentHash:
    #NittinS Snippets
    MASK=(1<<64)-1

    def splitmix64(self,x):
        x&=self.MASK
        x=(x+0x9e3779b97f4a7c15)&self.MASK
        x=(x^(x>>30))*0xbf58476d1ce4e5b9&self.MASK
        x=(x^(x>>27))*0x94d049bb133111eb&self.MASK
        return (x^(x>>31))&self.MASK

    def __init__(self,a):
        self.n=len(a)
        self.pref=[0]*(self.n+1)
        for i in range(self.n):
            x=ord(a[i]) if isinstance(a,str) else a[i]
            self.pref[i+1]=(self.pref[i]+self.splitmix64(x))&self.MASK

    def hash(self,l,r):
        return (self.pref[r+1]-self.pref[l])&self.MASK

    def equal(self,l1,r1,l2,r2):
        if r1-l1!=r2-l2:
            return False
        return self.hash(l1,r1)==self.hash(l2,r2)
