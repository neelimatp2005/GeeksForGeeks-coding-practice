class Solution:    
    def divisibleByDigits(self,s):
        #code here
        originalNum= int(s)
        split=list(s)#list can use only strings in python
        count=0
        
        for i in split:
      
            digit = int(i)         
            if digit != 0 and originalNum  % digit == 0  :
          
                count+=1
        
        return count        
