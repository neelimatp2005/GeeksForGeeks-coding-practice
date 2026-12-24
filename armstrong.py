class Solution:
    def armstrongNumber(self, n: int) -> bool:
        # code here
        num=len(str(n))
        ans=list(str(n))
        amstrong = 0
         
        for i in range (len(ans)) :
            a= int(ans[i])**num
            amstrong+=a
        if n==amstrong :
                   return True
        else :
                   return False
