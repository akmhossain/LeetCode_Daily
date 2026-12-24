class Solution:
    def isPalindrome(self, x: int) -> bool:
        # two pointer approach
        # while left pointer is - or 0 skip

        if x < 0 or (x != 0 and x % 10 == 0):
            return False # negative and 10s cannot be palin

        # 5225 ==> start from back and build second half from reverse, remove the elements
        # reversed half should be equal or less while looping
        # 52 | 25 ==> 52
        half = 0

        while half < x:
            half = (half * 10) + (x % 10) # multiply 10 and add next digit
            x = x//10
        
        return half == x or half//10 == x # account for odd length palin

