class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        avg = 0
        count = 0
        for L in range(len(arr)-k+1):
            avg += arr[L]
            for R in range(L+1, L+k):
                avg += arr[R]
            if avg/k >= threshold:
                count+=1
            avg = 0
        return count