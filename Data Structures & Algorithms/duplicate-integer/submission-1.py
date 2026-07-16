class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        map = {}
        for _,value in enumerate(nums):
            if value in map:
                return True
            map[value] = 1
        return False