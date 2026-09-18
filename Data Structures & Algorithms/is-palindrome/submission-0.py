class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        :type s: str
        :rtype: bool
        """
        cln = ''.join([c for c in s if c.isalnum()])
        temp = cln.lower()
        return cln.lower() == temp[::-1]
