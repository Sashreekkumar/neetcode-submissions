class Solution:
    def isHappy(self, n: int) -> bool:
        def sos(n: int) -> int:
            summ = 0
            while n:
                digit = n%10
                summ += digit ** 2
                n = n//10

            return summ
        
        slow = n
        fast = sos(n)

        while slow != fast:
            fast = sos(fast)
            fast = sos(fast)
            slow = sos(slow)
        
        if fast == 1:
            return True
        else:
            return False

        

            