class Solution:
    def thirdLargest(self,arr):
        # code here
       
    
        lst=list(arr)
        lst.sort()
       # return lst[2]
        
        if len(arr)<3  :
            return -1
               
        return lst[-3]
    
        #0thirLar= arrange[2] 
        #return thirLar
