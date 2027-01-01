# Hand of Straights (Medium)
# https://neetcode.io/problems/hand-of-straights/question

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False

        counter = {}
        for card in hand:
            counter[card] = counter.get(card, 0) + 1

        hand.sort()
        
        for cur_val in hand:
            cur_count = counter.pop(cur_val, 0)
            
            if cur_count > 0:
                for card in range(cur_val + 1, cur_val + groupSize):
                    if card in counter and counter[card] >= cur_count:
                        counter[card] -= cur_count
                    else:
                        return False
                
        return True

        


        
        
