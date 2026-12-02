class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        list.sort(nums)
        duplicates = set()
        print(nums)

        ans = []
        
        for thirdIndex in range(len(nums)):
            left = 0
            right = len(nums)-1
            if(thirdIndex == 0):
                left = 1
            elif(thirdIndex == len(nums)-1):
                right = len(nums)-2
            
            target = -1 * nums[thirdIndex]
            while(left < right):
                if(left == thirdIndex and left + 1 < right):
                    left += 1
                elif(right == thirdIndex and right - 1 > left):
                    right -= 1
                elif(left == thirdIndex and left + 1 >= right or right == thirdIndex and right - 1 <= left):
                    break
                
                twoSum = nums[left] + nums[right]
                if(twoSum < target):
                    left += 1
                elif(twoSum > target):
                    right -= 1
                elif(twoSum == target):
                    if tuple([nums[left], nums[right], nums[thirdIndex]]) not in duplicates:
                        ans.append(tuple([nums[left], nums[right], nums[thirdIndex]]))
                    #print(nums[left], " + ", nums[right], " = ", twoSum, " ", target)
                    duplicates.add(tuple([nums[left], nums[right], nums[thirdIndex]]))
                    duplicates.add(tuple([nums[left], nums[thirdIndex], nums[right]]))
                    duplicates.add(tuple([nums[right], nums[left], nums[thirdIndex]]))
                    duplicates.add(tuple([nums[right], nums[thirdIndex], nums[left]]))
                    duplicates.add(tuple([nums[thirdIndex], nums[right], nums[left]]))
                    duplicates.add(tuple([nums[thirdIndex], nums[left], nums[right]]))
                    left += 1
                    right -= 1
                
        return ans
