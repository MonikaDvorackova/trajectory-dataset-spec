import unittest
from main import validate
class Regression(unittest.TestCase):
    def row(self,**kwargs):
        return dict(episode_id='a',step=0,observation=[0],action=[0],reward=0,terminated=False,truncated=False,source='test') | kwargs
    def test_valid(self):
        self.assertEqual(validate([self.row(terminated=True)]),[])
    def test_invalid(self):
        self.assertTrue(validate([self.row(reward=float('nan'))]))
        self.assertTrue(validate([self.row(terminated='yes')]))
        self.assertTrue(validate([self.row(terminated=True),self.row(step=1)]))
