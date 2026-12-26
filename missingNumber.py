class Solution:
    def missingNum(self, arr: list[int]) -> int:
        # code here
        num=max(arr)
        ans=0
        an=0
        
       
        for i in range (0,num+1) :
            ans= ans+i
        for i in range(len(arr)) :
            an=an+arr[i]
            
        return ans-an
            
            
