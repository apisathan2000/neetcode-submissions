class Solution:
    def isPalindrome(self, s: str) -> bool:

        cleaned = "".join(char.lower() for char in s if char.isalnum() == True)

        start = 0
        end = len(cleaned) - 1

        while start < end:
            if cleaned[start] != cleaned[end]:
                return False
            else:
                start = start + 1
                end = end - 1

        return True