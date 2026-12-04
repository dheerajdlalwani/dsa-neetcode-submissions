class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = "".join(s.split())
        length = len(s)
        for i in range(length):
            if not s[i].isalnum():
                s = s.replace(s[i], "-")
        s = s.replace("-", "")
        length = len(s)
        for i in range(length):
            if s[i] != s[length-i-1]:
                return False
        return True
        
