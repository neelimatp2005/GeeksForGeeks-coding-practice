def rotateArray(arr: list, k: int) -> list:
    # Write your code here.
   
     arr[:]=arr[k:]+arr[:k]
    return arr   
