class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        string1={}
        string2={}
        

        for i in s:
            string1[i]=string1.get(i,0)+1

        for i in t:
            string2[i]=string2.get(i,0)+1

        return string1==string2
        


            
