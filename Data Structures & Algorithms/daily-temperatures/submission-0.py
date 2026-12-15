class Solution:
    def dailyTemperatures(self, temp: List[int]) -> List[int]:
        res =[0]*len(temp)
        stack=[]
        for i, t in enumerate(temp):
            while stack and t > temp[stack[-1]]:
                pre_indx = stack.pop()
                res[pre_indx] = i - pre_indx
            stack.append(i)
        return res