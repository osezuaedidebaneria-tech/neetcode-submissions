class Solution:
    def bi_search(self, l: int, r: int, nums:List[int], target: int) -> int:
        if l> r:
            return -1 
        mid = (l+r)//2

        if (nums[mid] == target):
            return mid 
        elif(nums[mid] < target):
            return self.bi_search(mid+1, r, nums, target)
        elif(nums[mid] > target):
            return self.bi_search(0, mid-1, nums, target )
    
    
    def search(self, nums: List[int], target: int) -> int:
        return self.bi_search(0, len(nums)- 1, nums, target)

