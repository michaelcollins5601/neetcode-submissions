# Task Scheduler (Medium)
# https://neetcode.io/problems/task-scheduling/question

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = [0] * 26
        
        for task in tasks:
            count[ord(task) - ord('A')] += 1
        
        max_count = max(count)

        total = 0
        for num in count:
            if num == max_count:
                total += 1
        
        return max(len(tasks), (max_count - 1) * (n + 1) + total)
