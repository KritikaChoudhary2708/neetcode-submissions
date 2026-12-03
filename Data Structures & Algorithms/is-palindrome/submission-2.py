class Solution:

    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:  # <-- 1. Add outer loop to check every pair
            while l < r and not s[l].isalnum():
                l += 1
            while l < r and not s[r].isalnum():
                r -= 1

            if s[l].lower() != s[r].lower():
                return False

            l += 1  # <-- 2. Advance both pointers inward after a match
            r -= 1

        return True