from __future__ import print_function
import unittest
from sa.technical_debt_impact import tdi_case_1

class TestBugPartial(unittest.TestCase):
    def test_one_case(self):
        self.assertTrue(tdi_case_1('x', True, 1, 3))
