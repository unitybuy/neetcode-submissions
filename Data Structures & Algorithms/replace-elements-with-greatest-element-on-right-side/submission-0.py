class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        big = 0
        for i in range (len(arr)-1, -1, -1):
            if i == len(arr)-1:
                big = arr[i]
                arr[i]= -1
            else:
                if arr[i]< big:
                    arr[i] = big
                else:
                    arr[i],big = big, arr[i]
        return arr