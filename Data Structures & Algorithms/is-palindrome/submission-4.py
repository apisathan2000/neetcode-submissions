class Solution:
    def isPalindrome(self, s: str) -> bool:

        pStart = 0
        pEnd = len(s) - 1

        while pStart < pEnd:
            if not s[pStart].isalnum():
                pStart += 1
                continue
            if not s[pEnd].isalnum():
                pEnd -= 1
                continue
            if s[pStart].lower() == s[pEnd].lower():
                pStart += 1
                pEnd -= 1
            else:
                return False

        return True