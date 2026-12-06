import unittest
from assess import assess

class Tests(unittest.TestCase):
    def row(self):
        return dict(process='Demo',monthly_volume=100,minutes_per_item=12,loaded_hourly_cost=30,automation_fraction=.5,review_minutes_per_item=6,monthly_tool_cost=20,implementation_cost=260,risk='medium')
    def test_value(self):
        r=assess(self.row())
        self.assertEqual(r['monthly_hours_released'],5)
        self.assertEqual(r['monthly_net_modeled_value'],130)
        self.assertEqual(r['payback_months'],2)
        self.assertTrue(r['review_required'])
    def test_fraction(self):
        r=self.row();r['automation_fraction']=1.1
        with self.assertRaises(ValueError): assess(r)
    def test_no_payback(self):
        r=self.row();r['monthly_tool_cost']=200
        self.assertIsNone(assess(r)['payback_months'])
    def test_review_exceeds_manual(self):
        r=self.row();r['review_minutes_per_item']=15
        self.assertEqual(assess(r)['monthly_hours_released'],0)
