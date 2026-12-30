class Solution:
    def reverseVowels(self, s: str) -> str:
        s = list(s)
        l, r = 0, len(s) - 1
        vow = "aeiou"
        while l <= r:
            if s[l].lower() in vow and s[r].lower() in vow:
                s[l], s[r] = s[r], s[l]
                l += 1
                r -= 1
            elif s[l].lower() not in vow and s[r].lower() in vow:
                l += 1
            elif s[l].lower() in vow and s[r].lower() not in vow:
                r -= 1
            else:
                l += 1
                r -= 1
        return "".join(s)
