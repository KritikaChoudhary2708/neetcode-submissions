class Solution:
    def twoSum(self, num: List[int], target: int) -> List[int]:
        l, r = 0, len(num)-1
        while l < r:
            t = num[l] + num[r]
            if t == target:
                return [l+1, r+1]
            if t < target:
                l+=1
            else: 
                r-=1
        return []