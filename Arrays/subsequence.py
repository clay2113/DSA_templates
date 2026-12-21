#LONGEST PALINDROMIC SUBSEQUENCES   ---> N^2 SOLUTION
    def lps(s):
        #Template by NittinS  ---> https://github.com/clay2113/DSA_templates
        dp=[[0 if i<=j else float("-inf") for i in range(len(s))] for j in range(len(s))]
        for i in range(len(s)):
            dp[i][i]=1
        for i in range(len(s)-1):
            dp[i][i+1]=2 if s[i]==s[i+1] else 1
        for i in range(3,len(s)+1):
            for j in range(len(s)-i+1):
                if s[j]==s[j+i-1]:
                    dp[j][j+i-1]=2+dp[j+1][j+i-2]
                dp[j][j+i-1]=max(dp[j][j+i-1],dp[j][j+i-2],dp[j+1][j+i-1])
        return dp[0][len(s)-1]


#LONGEST COMMON SUBSEQUNCE    N*M / w TIME
def lcs(s1: str, s2: str) -> int:
    #Template by NittinS  ---> https://github.com/clay2113/DSA_templates
            if len(s1)<len(s2):
                s1,s2=s2,s1
            char_mask = {}
            for j,ch in enumerate(s2):
                char_mask[ch] = char_mask.get(ch,0)|(1<<j)
            row=0
            for ch in s1:
                mask=char_mask.get(ch, 0)
                if not mask:
                    continue
                x=row|mask
                y=(row<<1)|1
                row=x&(x^(x-y))
            return row.bit_count()


#LONGEST INCREASING SUBSEQUENCE    N^2 TIME
def lis_n2(nums):
    #Template by NittinS  ---> https://github.com/clay2113/DSA_templates
    n=len(nums)

    dp=[1]*n

    for i in range(n):
        for j in range(i):
            if nums[j]<nums[i]:
                dp[i]=max(dp[i],dp[j]+1)
    return max(dp) if nums else 0


#LONGEST INCREASING SUBSEQUENCE NLOGN
#TC: O(nlogn)
#SC: O(n)
def lis_nlogn(nums):
    #Template by NittinS  ---> https://github.com/clay2113/DSA_templates
    tails=[]
    for x in nums:
        idx=bisect_left(tails,x)
        if idx==len(tails):
            tails.append(x)
        else:
            tails[idx]=x
    return len(tails)
