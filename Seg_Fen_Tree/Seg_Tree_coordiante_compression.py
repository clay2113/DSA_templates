"""MIN SEGMENT TREE"""    # FOR COMPRESSED COORDINATES + GLOBAL ADD + RANGE MIN + POINT UPDATES

# Build: O(N logN)
# Global add: O(1)
# Point update: O(logN)
# Range min query: O(logN)
# View: O(N)

from bisect import bisect_left,bisect_right

class SegTreeMin:
    #Template by NittinS --> https://github.com/clay2113/DSA_templates
    def __init__(self,a):
        self.x=sorted(set(a))
        self.n=len(self.x)
        self.mp={v:i for i,v in enumerate(self.x)}
        self.inf=float('inf')
        self.seg=[self.inf]*(self.n<<1)
        self.lazy=0

    def add_all(self,v):
        self.lazy+=v

    def view(self):
        v=self.lazy
        return [x+v for x in self.seg[self.n:]]

    def update(self,x,v):
        p=self.mp[x]+self.n
        self.seg[p]=v-self.lazy
        while p>1:
            p>>=1
            self.seg[p]=min(self.seg[p<<1],self.seg[p<<1|1])

    def query(self,l,r):
        n=self.n
        x=self.x
        l=bisect_left(x,l)+n
        r=bisect_right(x,r)+n
        seg=self.seg
        res=self.inf
        while l<r:
            if l&1:
                res=min(res,seg[l])
                l+=1
            if r&1:
                r-=1
                res=min(res,seg[r])
            l>>=1
            r>>=1
        return res+self.lazy
    #Template by NittinS --> https://github.com/clay2113/DSA_templates




"""MAX SEGMENT TREE"""    # FOR COMPRESSED COORDINATES + GLOBAL ADD + RANGE MAX + POINT UPDATES

# Build: O(N logN)
# Global add: O(1)
# Point update: O(logN)
# Range max query: O(logN)
# View: O(N)

from bisect import bisect_left,bisect_right

class SegTreeMax:
    #Template by NittinS --> https://github.com/clay2113/DSA_templates
    def __init__(self,a):
        self.x=sorted(set(a))
        self.n=len(self.x)
        self.mp={v:i for i,v in enumerate(self.x)}
        self.inf=float('-inf')
        self.seg=[self.inf]*(self.n<<1)
        self.lazy=0

    def add_all(self,v):
        self.lazy+=v

    def view(self):
        v=self.lazy
        return [x+v for x in self.seg[self.n:]]

    def update(self,x,v):
        p=self.mp[x]+self.n
        self.seg[p]=v-self.lazy
        while p>1:
            p>>=1
            self.seg[p]=max(self.seg[p<<1],self.seg[p<<1|1])

    def query(self,l,r):
        n=self.n
        x=self.x
        l=bisect_left(x,l)+n
        r=bisect_right(x,r)+n
        seg=self.seg
        res=self.inf
        while l<r:
            if l&1:
                res=max(res,seg[l])
                l+=1
            if r&1:
                r-=1
                res=max(res,seg[r])
            l>>=1
            r>>=1
        return res+self.lazy

    #Template by NittinS --> https://github.com/clay2113/DSA_templates
