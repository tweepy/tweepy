import datetime
import unittest

from tweepy.utils import *


class TweepyUtilsTests(unittest.TestCase):

    def test_parse_datetime_converts_offsets_to_utc(self):
        expected = datetime.datetime(
            2024, 1, 1, 23, 45, 0, 123000, tzinfo=datetime.timezone.utc
        )
        for stamp in ("2024-01-02T05:15:00.123+05:30",
                      "2024-01-01T19:45:00.123-04:00",
                      "2024-01-01T23:45:00.123Z"):
            with self.subTest(stamp=stamp):
                result = parse_datetime(stamp)
                self.assertEqual(result, expected)
                self.assertIs(result.tzinfo, datetime.timezone.utc)

    def testlist_to_csv(self):
        self.assertEqual("1,2,3", list_to_csv([1,2,3]))
        self.assertEqual("bird,tweet,nest,egg",
                         list_to_csv(["bird", "tweet", "nest", "egg"]))
