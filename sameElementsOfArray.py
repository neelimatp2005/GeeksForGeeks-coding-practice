class Solution:
    def checkPermutation(self, a: list[int], b: list[int]) -> bool:
        # code here
        
        a.sort()
        b.sort()
        if a  == b  :
            return True
        else :
            return False
