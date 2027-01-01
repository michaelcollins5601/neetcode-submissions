# Car Fleet (Medium)
# https://neetcode.io/problems/car-fleet/question

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        pairs = [(position[i], speed[i]) for i in range(len(position))]
        pairs.sort(reverse = True)
        for p, s in pairs:
            time = (target - p) / s
            if not stack or stack[-1] < time:
                stack.append(time)
            
        return len(stack)



        
