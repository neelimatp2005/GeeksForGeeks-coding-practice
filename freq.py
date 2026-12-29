class Solution:
    def frequencyCount(self, arr):
        #  code here

        freq=[]
        for i in range (1,len(arr)+1):
            freq.append (arr.count(i))
        return freq
