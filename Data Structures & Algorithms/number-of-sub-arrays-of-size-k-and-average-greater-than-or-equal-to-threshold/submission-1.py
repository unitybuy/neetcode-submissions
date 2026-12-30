class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        avg = 0
        count = 0
        for i in range(k):
            avg += arr[i]
        if avg >= threshold *k :
            count +=1
        for j in range(k, len(arr)):
            avg = avg + arr[j]- arr[j-k]
            if avg >= threshold * k:
                count+=1
        return count