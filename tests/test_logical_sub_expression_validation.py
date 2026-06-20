from __future__ import print_function
import unittest
from sa.logical_sub_expression_validation import lsv_case_1

class TestBugPartial(unittest.TestCase):
    def test_one_case(self):
        self.assertTrue(lsv_case_1('x', True, 1, 3))
