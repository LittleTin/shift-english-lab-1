import unittest
from verify_foreground_witness import verify,SHOWN,CLOSED,READING
def evt(typ,t,vis='visible',trusted=None,clock=None):
    return dict(type=typ,monoMs=t,vis=vis,trusted=trusted,countdown=clock)
def witness(rows):return {'schema':2,'droppedSamples':0,'reports':rows}
def timeline(closing,hidden=False):
    base=[evt('start',0),evt(SHOWN,2000),evt('visibilitychange',3500,'hidden',True)]
    if not hidden:base.append(evt('visibilitychange',9500,'visible',True))
    es=evt(CLOSED,closing,'hidden' if hidden else 'visible')
    return witness(base+[es,evt(READING,closing+5,'visible',clock='75:00')])
class Witness(unittest.TestCase):
    def test_visible_signed_sum(self):
        s=verify(timeline(13000),True)
        self.assertEqual(s['foregroundMs'],5000)
        self.assertEqual(s['wallMs'],11000)
        self.assertIsNone(s['uninterruptedFrameSpanMs'])
    def test_wall_time_can_hide_shortfall(self):
        with self.assertRaisesRegex(ValueError,'4999.000 ms'):
            verify(timeline(12999),True)
    def test_hidden_close_not_accepted(self):
        with self.assertRaisesRegex(ValueError,'foreground'):
            verify(timeline(7050,True),True)
    def test_wrong_reading_timer(self):
        q=timeline(13000);q['reports'][-1]['countdown']='74:59'
        with self.assertRaisesRegex(ValueError,'75:00'):verify(q,True)
    def test_synthetic_visibility_no_native_credit(self):
        q=timeline(13000);q['reports'][2]['trusted']=False
        with self.assertRaisesRegex(ValueError,'not trusted'):verify(q,True)
    def test_uninterrupted(self):
        q=witness([evt('start',0),evt(SHOWN,100),evt(CLOSED,5100),evt(READING,5105,clock='75:00')])
        self.assertEqual(verify(q)['foregroundMs'],5000)
        with self.assertRaisesRegex(ValueError,'Re-hide'):verify(q,True)
if __name__=='__main__':unittest.main()
