class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        con_sum = 0
        max_sum = []
        for i in nums:
            if i == 1:
                con_sum +=1
            else:
                max_sum.append(con_sum)
                con_sum =0
        max_sum.append(con_sum)
        return max(max_sum)
        