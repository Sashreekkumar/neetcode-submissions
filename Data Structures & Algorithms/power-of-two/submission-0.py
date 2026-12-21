class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n==0:
            return False
        
        xor_op = n&(n-1)
        if xor_op==0:
            return True
        else:
            return False
        