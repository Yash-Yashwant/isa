class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        lcp=[]
        i=0
        str1=strs[0]

        while i<len(str1):
            j=1
            # if i == len(strs[j]): return "".join(lcp)
            while j<len(strs):
                if i < len(strs[j]) and strs[0][i] == strs[j][i]:
                    j+=1
                else:
                    return "".join(lcp)
            lcp.append(strs[0][i])
            i+=1

        return "".join(lcp)




        
            
        