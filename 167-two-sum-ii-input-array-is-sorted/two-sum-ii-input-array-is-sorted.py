class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        # two pointer approach
        # while r is >= target, move back
        # then if l + r > target, move r back
        # if l + r < target, move l forward

        l,r = 0,len(numbers) - 1

        while l < r:
            s = numbers[l] + numbers[r]
            if s > target:
                r -= 1
            elif s < target:
                l += 1
            else:
                return [l+1, r+1] 

            
            
