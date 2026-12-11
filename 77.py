class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result=[]
        nums=[]
        for i in range(1,n+1):
            nums.append(i)
        def combination(start,path):
            if len(path)==k:
                result.append(path)
                return
            for j in range(start,n):
                combination(j+1,path+[nums[j]])   
        combination(0,[])
        return result
