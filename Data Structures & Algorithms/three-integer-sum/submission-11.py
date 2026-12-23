from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for index, value in enumerate(nums):

            if index > 0 and value == nums[index - 1]:
                continue

            pLeft = index + 1
            pRight = len(nums) - 1

            while pLeft < pRight:

                total = value + nums[pLeft] + nums[pRight]

                if total < 0:
                    pLeft += 1
                elif total > 0:
                    pRight -= 1
                elif total == 0:

                    res.append([value, nums[pLeft], nums[pRight]])
                    pLeft += 1

                    while pLeft < pRight and nums[pLeft] == nums[pLeft - 1]:
                        pLeft += 1

        return res