class Solution:
	def reverseDigits(self, n: int) -> int:
		# Code here
		string = str(n)
		split= list(string)
		split.reverse()
		
		ans= ''.join(split)
		return ans
