class Solution:
        
    def hasDuplicate(self, nums: list[int]) -> bool:
        nums.sort()
        
        for idx, curr_num in enumerate(nums):

            if idx < len(nums) - 1:
                # print(f"testing: list[{idx}] = {curr_num} and list[{idx+1}] = {nums[idx + 1]} ")
                if curr_num == nums[idx + 1]:
                    return True


        return False 