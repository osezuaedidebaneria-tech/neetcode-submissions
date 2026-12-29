class Solution:
    def rotateSearch(self, l: int, r: int, nums: List[int], target) -> int:
        if (l > r):
            return -1
        mid = (l+r) //2
        if nums[mid] == target:
            return mid
        if nums[l] <= nums[mid]:
            if nums[l] <= target < nums[mid]:
                return self.rotateSearch (l, mid-1, nums, target)
            return self.rotateSearch(mid + 1, r, nums, target)
        else:
            if nums[mid] < target <= nums[r]:
                return self.rotateSearch (mid +1, r, nums, target)
            return self.rotateSearch(l, mid-1, nums, target)
    
    
    def search(self, nums: List[int], target: int) -> int:
        return self.rotateSearch(0,len(nums) -1, nums, target)
        