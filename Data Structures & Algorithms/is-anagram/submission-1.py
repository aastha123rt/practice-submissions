class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        m=list(s)
        n=list(t)
        m.sort()
        n.sort()
        if(len(m)==len(n) and sorted(m)==sorted(n)):
            return True
          
        return False