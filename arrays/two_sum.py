class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(0, len(nums)):
            ptr1 = nums[i]
            for j in range(i + 1, len(nums)):
                ptr2 = nums[j]
                if ptr1 + ptr2 == target:
                    listo = [i, j]
                    return listo

        return None
