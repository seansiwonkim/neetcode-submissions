class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []


        return self.helper(nums, nums, len(nums))
    
    def helper(self, SAME: List[int], nums: List[int], n) -> List[List[int]]:
        if(n==0):
            return [nums]
        

        newArray = []
        for i in nums:
            if(SAME[n-1] == i):
                continue
            else:
                newArray.append(i)

        return self.helper(SAME, nums, n-1) + self.helper(SAME, newArray, n-1)
        