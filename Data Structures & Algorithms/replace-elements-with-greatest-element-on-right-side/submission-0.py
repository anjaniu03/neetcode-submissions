class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        maxnum = -1
        for i in range(len(arr) - 1, -1, -1):
            new_max = max(maxnum, arr[i])
            arr[i] = maxnum
            maxnum = new_max
        return arr
