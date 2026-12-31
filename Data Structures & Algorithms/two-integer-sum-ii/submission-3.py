class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        result = []
        l =0 
        r = len(numbers) -1

        while(l<=r):
            if numbers[l] + numbers[r] == target:
                result.append(l+1)
                result.append(r+1)
                break
            elif numbers[l] + numbers[r] > target:
                r-=1
            else:
                l+=1
        return result         