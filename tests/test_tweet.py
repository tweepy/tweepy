import json
import unittest
from datetime import datetime, timezone

from tweepy import Tweet


class TweepyTweetTests(unittest.TestCase):

    def test_edit_controls_preserve_json(self):
        data = {
            "id": "123",
            "text": "Example",
            "edit_history_tweet_ids": ["123"],
            "edit_controls": {
                "edits_remaining": "5",
                "editable_until": "2023-09-03T16:46:34.000Z",
                "is_edit_eligible": True,
            },
        }
        original = json.dumps(data)

        tweet = Tweet(data)

        self.assertEqual(json.dumps(tweet.data), original)
        self.assertEqual(tweet.edit_controls["edits_remaining"], 5)
        self.assertEqual(
            tweet.edit_controls["editable_until"],
            datetime(2023, 9, 3, 16, 46, 34, tzinfo=timezone.utc)
        )
