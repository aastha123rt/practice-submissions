class Solution:
    def isValid(self, s: str) -> bool:
        match={')':'(',']':'[','}':'{'}
        st=[]
        for s1 in s:
            if s1 in match:
                if not st or st.pop()!=match[s1]:
                    return False
            else:
                st.append(s1)
        return not st


        