class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        n  = len(s)
        l = 0
        r = n-1
        while l < r:
            if not s[l].isalnum():
                l = l+1
                continue
            elif not s[r].isalnum():
                r = r-1
                continue
            if s[l] != s[r]:
                return False
            else:
                l = l+1
                r = r-1
        return True