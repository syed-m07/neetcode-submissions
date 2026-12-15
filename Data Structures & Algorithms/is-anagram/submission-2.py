class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        s_count = {}
        for char in s:
            s_count.setdefault(char, 0)
            s_count[char] += 1

        t_count = {}
        for char in t:
            t_count.setdefault(char, 0)
            t_count[char]+=1

        return s_count == t_count
        
