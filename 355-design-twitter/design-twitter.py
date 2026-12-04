import heapq
from typing import Dict, List, Optional, Set, Tuple


class Tweet:
    def __init__(self, tweet_id: int, timestamp: int, next_tweet: Optional["Tweet"] = None):
        self.tweet_id: int = tweet_id
        self.timestamp: int = timestamp
        self.next: Optional["Tweet"] = next_tweet


class Twitter:
    def __init__(self):
        self.time: int = 0
        self.following: Dict[int, Set[int]] = {}
        self.tweets: Dict[int, Optional[Tweet]] = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        head: Optional[Tweet] = self.tweets.get(userId)
        self.tweets[userId] = Tweet(tweet_id=tweetId, timestamp=self.time, next_tweet=head)

    def getNewsFeed(self, userId: int) -> List[int]:
        sources: Set[int] = set(self.following.get(userId, set()))
        sources.add(userId)

        # Min-heap stores (-timestamp, tweet_id, next_tweet_node)
        heap: List[Tuple[int, int, Optional[Tweet]]] = []
        for uid in sources:
            node: Optional[Tweet] = self.tweets.get(uid)
            if node is not None:
                heap.append((-node.timestamp, node.tweet_id, node.next))

        heapq.heapify(heap)
        feed: List[int] = []

        while heap and len(feed) < 10:
            _, tweet_id, next_node = heapq.heappop(heap)
            feed.append(tweet_id)
            if next_node is not None:
                heapq.heappush(heap, (-next_node.timestamp, next_node.tweet_id, next_node.next))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        if followerId not in self.following:
            self.following[followerId] = set()
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        if followerId in self.following:
            self.following[followerId].discard(followeeId)
