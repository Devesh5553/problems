class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = ""
        for c in s:
            if (97 <= ord(c) <= 122) or (65 <= ord(c) <= 90) or (c in "0123456789"):
                res += c.lower()
            else:
                continue
        return res == res[::-1]
            