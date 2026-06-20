from __future__ import print_function
import unittest
from sa.total_logical_combinatorial_coverage import tlcc_case_1

class TestBugPartial(unittest.TestCase):
    def test_one_case(self):
        self.assertTrue(tlcc_case_1('x', True, 1, 3))
