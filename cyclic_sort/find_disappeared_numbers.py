class Solution:
    def findDisappearedNumbers(self, nums):
        i = 0
        n = len(nums)
        while i < n:
            correct = nums[i] - 1
            if nums[i] != nums[correct]:
                nums[i], nums[correct] = nums[correct], nums[i]
            else:
                i += 1
        res = []
        for i in range(n):
            if nums[i] != i + 1:
                res.append(i + 1)
        return res
