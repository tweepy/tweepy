import unittest
from functools import partial

from tweepy import Client, Paginator
from tweepy.asynchronous import AsyncPaginator


class PartialPaginationTests(unittest.IsolatedAsyncioTestCase):
    def test_search_token(self):
        def search_recent_tweets(query, *, next_token):
            self.assertEqual((query, next_token), ("cats", "page2"))
            return Client()._construct_response({})

        search = partial(search_recent_tweets, "cats")
        self.assertEqual(len(list(Paginator(search, pagination_token="page2"))), 1)

    async def test_async_pagination_token(self):
        async def get_users_tweets(user_id, *, pagination_token):
            self.assertEqual((user_id, pagination_token), (42, "page2"))
            return Client()._construct_response({})

        tweets = partial(get_users_tweets, 42)
        pages = AsyncPaginator(tweets, pagination_token="page2")
        self.assertEqual(len([page async for page in pages]), 1)
