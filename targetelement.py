class Solution:
    def search(self, arr: list[int], x: int) -> int:
        # code here
        for i in range (len(arr)) :
            
            if x == arr[i] :
                return i
           # else :
        return -1
