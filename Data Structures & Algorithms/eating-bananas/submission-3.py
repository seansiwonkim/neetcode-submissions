class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        minEatingSpeed = max(piles)

        while left < right:
            middle = (left + right) // 2

            eatingTime = 0
            for bananas in piles:
                eatingTime += bananas // middle + (1 if bananas % middle != 0 else 0)

            if(minEatingSpeed < middle):
                right = middle - 1
            elif(minEatingSpeed > middle):
                if(eatingTime <= h):
                    minEatingSpeed = middle
                    right = middle - 1
                else:
                    left = middle + 1
        
        checkLeftTime = 0
        for bananas in piles:
            checkLeftTime += bananas // left + (1 if bananas % left != 0 else 0)

        checkRightTime = 0
        for bananas in piles:
            checkRightTime += bananas // right + (1 if bananas % right != 0 else 0)
        
        if(left < minEatingSpeed):
            if checkLeftTime <= h:
                minEatingSpeed = left
        
        if(right < minEatingSpeed):
            if checkRightTime <= h:
                minEatingSpeed = right
        
        return minEatingSpeed
        

