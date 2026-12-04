import math
from typing import List

class Solution:
    def simplifiedFractions(self, n: int) -> List[str]:
        result = []
        
        # Denominator goes from 2 to n (since denominator = 1 yields no fraction between 0 and 1)
        for den in range(2, n + 1):
            # Numerator must be strictly less than denominator so the fraction is < 1
            for num in range(1, den):
                if math.gcd(num, den) == 1:
                    result.append(f"{num}/{den}")
                    
        return result