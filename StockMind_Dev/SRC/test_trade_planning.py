import unittest
from stockmind.application.trade_planning.trade_planning_use_case import TradePlanningUseCase
class TradePlanningTests(unittest.TestCase):
 def test_example_with_fees(self):
  p=TradePlanningUseCase.calculate(10000,1,250,240,270,1,1)
  self.assertEqual(p.quantity,9)
  self.assertEqual(p.net_loss_at_stop,92)
  self.assertEqual(p.net_profit_at_target,178)
  self.assertLessEqual(p.net_loss_at_stop,p.risk_budget)
 def test_capital_limit(self):
  p=TradePlanningUseCase.calculate(1000,100,250,240,270,0,0)
  self.assertEqual(p.quantity,4)
 def test_zero_shares(self):
  p=TradePlanningUseCase.calculate(100,1,250,240,270,0,0)
  self.assertEqual(p.quantity,0)
 def test_invalid_stop(self):
  with self.assertRaises(ValueError):TradePlanningUseCase.calculate(10000,1,250,260,270)
 def test_invalid_fees(self):
  with self.assertRaises(ValueError):TradePlanningUseCase.calculate(10000,1,250,240,270,-1,0)
