import heapq

class Twitter(object):

    def __init__(self):
        self.tweet_clock = 0                 # goes up by 1 per tweet, so bigger = newer
        self.tweets_by_user = {}             # user -> list of (time, tweetId), oldest first
        self.people_followed_by = {}         # user -> set of users they follow

    def postTweet(self, userId, tweetId):
        if userId not in self.tweets_by_user:
            self.tweets_by_user[userId] = []
        self.tweets_by_user[userId].append((self.tweet_clock, tweetId))
        self.tweet_clock += 1

    def getNewsFeed(self, userId):
        # the user sees their own tweets plus everyone they follow
        authors_to_show = set(self.people_followed_by.get(userId, set()))
        authors_to_show.add(userId)

        # start the heap with each author's newest tweet (minus time = newest on top)
        newest_first = []
        for author in authors_to_show:
            their_tweets = self.tweets_by_user.get(author, [])
            if len(their_tweets) > 0:
                last_position = len(their_tweets) - 1
                tweet_time, tweet_id = their_tweets[last_position]
                heapq.heappush(newest_first, (-tweet_time, tweet_id, author, last_position))

        feed = []
        while len(newest_first) > 0 and len(feed) < 10:
            negative_time, tweet_id, author, position = heapq.heappop(newest_first)
            feed.append(tweet_id)

            # bring in this author's next older tweet
            has_older_tweet = (position > 0)
            if has_older_tweet:
                older_time, older_id = self.tweets_by_user[author][position - 1]
                heapq.heappush(newest_first, (-older_time, older_id, author, position - 1))

        return feed

    def follow(self, followerId, followeeId):
        if followerId == followeeId:
            return
        if followerId not in self.people_followed_by:
            self.people_followed_by[followerId] = set()
        self.people_followed_by[followerId].add(followeeId)

    def unfollow(self, followerId, followeeId):
        if followerId in self.people_followed_by:
            self.people_followed_by[followerId].discard(followeeId)