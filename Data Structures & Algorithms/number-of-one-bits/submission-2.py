import math

class Solution:
    def hammingWeight(self, n: int) -> int:
        if n==0:
            return 0
        if n==1:
            return 1

        count = math.floor(math.log2(n)+1)
        counter = 0
        for i in range(count):
            if n&1:
                counter+=1
            n = n>>1

        return counter