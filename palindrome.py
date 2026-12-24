class Solution:
    def isPalindrome(self, n):
		# code here
		n=str(n)
		rev=n[::-1]
		if n==rev :
		    return True
		else :
		    return False
