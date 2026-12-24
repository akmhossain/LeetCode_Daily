class Solution:
    def isPalindrome(self, x: int) -> bool:
        # two pointer approach
        # while left pointer is - or 0 skip

        x = str(x)
        l,r = 0,len(x)-1

        while l < r:
            if x[l] == '-':
                return False 
            elif x[l] == x[r]:
                l += 1
                r -= 1
            else:
                return False
        
        return True
            