class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        j=0
        i=0
        while j<=len(t)-1 and i <=len(s)-1:
            if t[j]==s[i]:
                i+=1

            j+=1

        return i==len(s) 
            






       
            
