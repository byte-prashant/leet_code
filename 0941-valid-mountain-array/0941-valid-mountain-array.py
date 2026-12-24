class Solution:
    def validMountainArray(self, arr: list[int]) -> bool:

    
        
        up = 0
        lst_val = arr[0]


        for val in arr[1:]:

            if up==1 or up ==0 :

                if  lst_val < val:
                    up = 1
                elif lst_val ==val:
                    up =0
                else:
                    if up == 1:
                        up = 2 
                    else:
                        return False
                    

                
            else:

                if  not lst_val > val:
                    return False
            print(up)
            lst_val = val

        return True if up ==2 else False

        


class Solution:
    def validMountainArray(self, arr: List[int]) -> bool:
        n = len(arr)
        i = 0

       
        while i+1 < n and arr[i] < arr[i+1]:
            i += 1

  
        if i == 0 or i == n-1:
            return False


        while i+1 < n and arr[i] > arr[i+1]:
            i += 1

        return i == n-1

class Solution:
    def validMountainArray(self, arr: list[int]) -> bool:
        n = len(arr)

        if n < 3 or arr[0] >= arr[1]:
            return False

        decreasing = False

        for i in range(1, n):

            if arr[i] == arr[i - 1]:
                return False

            if arr[i] < arr[i - 1]:
                decreasing = True

            elif decreasing:
                return False

        return decreasing
                
                 


        