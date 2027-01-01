# Time Based Key Value Store (Medium)
# https://neetcode.io/problems/time-based-key-value-store/question

class TimeMap:
    def __init__(self):
        self.store = {} 

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = ([], [])
        times, vals = self.store[key]
        times.append(timestamp)
        vals.append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""

        res = ""
        times, vals = self.store[key]
        low, high = 0, len(times) - 1
        
        while low <= high:
            mid = (low + high) // 2
            if times[mid] <= timestamp:
                res = vals[mid]
                low = mid + 1 
            else:
                high = mid - 1

        return res


