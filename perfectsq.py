class Solution:
    def isPerfect(self, n):
        # code here 
        add=0
        for i in range (1,n-1):
            if n%i==0 :
               add+=i
        if add == n :
                    return True
        else :
                    return False
            
