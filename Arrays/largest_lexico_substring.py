def max_lex(s):
            n=len(s)
            i,j,k,p=-1,0,1,1
            while j+k<n:
                a,b=s[i+k],s[j+k]
                if a==b:
                    if k==p:
                        j+=p
                        k=1
                    else:
                        k+=1
                elif a>b:
                    j+=k
                    p=j-i
                    k=1
                else:
                    i=j
                    j=i+1
                    k=p=1
            return i+1
