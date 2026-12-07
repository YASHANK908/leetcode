from collections import Counter
class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        result=[]
        if len(s)<len(p):
            return result
        p_count=Counter(p)
        window_count=Counter()
        k=len(p)
        for i in range(k):
            window_count[s[i]]=window_count.get(s[i],0)+1
        
        if window_count==p_count:
            result.append(0)
        for i in range(k,len(s)):
            outgoing=s[i-k]
            incoming=s[i]
            window_count[outgoing]-=1
            if window_count[outgoing]==0:
                del window_count[outgoing]
            window_count[incoming]+=1
            if window_count==p_count:
                result.append(i-k+1)
        return result
        