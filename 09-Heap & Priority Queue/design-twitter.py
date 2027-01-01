# Design Twitter (Medium)
# https://neetcode.io/problems/design-twitter-feed/question

class Twitter:

    def __init__(self):
        self.time = 0
        self.following = defaultdict(set)     
        self.tweets = defaultdict(list)       

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        min_heap = []

        for time, tweetId in reversed(self.tweets[userId]):
            heapq.heappush(min_heap, (time, tweetId))
            if len(min_heap) == 10:
                break

        for followeeId in self.following[userId]:
            count = 0
            for time, tweetId in reversed(self.tweets[followeeId]):
                heapq.heappush(min_heap, (time, tweetId))
                if len(min_heap) > 10:
                    heapq.heappop(min_heap)

                count += 1
                if count == 10:
                    break

        res = []
        while min_heap:
            res.append(heapq.heappop(min_heap)[1])

        res.reverse()
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)

