from collections import Counter
class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        p_count=Counter(p)
        window_count=Counter()
        window_size=len(p)
        result=[]
        left=0

        for right in range(len(s)):
            window_count[s[right]]=window_count.get(s[right],0)+1
            if right-left+1>window_size:
                window_count[s[left]]-=1
                if window_count[s[left]]==0:
                    del window_count[s[left]]
                left+=1
            
            if right-left+1==window_size:
                if window_count==p_count:
                    result.append(left)
        return result

        