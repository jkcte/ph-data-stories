import unittest,numpy as np
from ols import fit_ols,predict,sse
class Tests(unittest.TestCase):
    def test_demo(self):
        m,b=fit_ols([1,2,3],[2,6,7])
        self.assertAlmostEqual(m,2.5);self.assertAlmostEqual(b,0)
        self.assertEqual(predict([1,2,3],m,b),[2.5,5.,7.5])
        self.assertAlmostEqual(sse([1,2,3],[2,6,7],m,b),1.5)
        self.assertAlmostEqual(sse([1,2,3],[2,6,7],0,5),14)
        self.assertAlmostEqual(sse([1,2,3],[2,6,7],1,3),6)
        self.assertAlmostEqual(predict([120/50],m,b)[0],6)
    def test_lstsq(self):
        rng=np.random.default_rng(42)
        for n in (3,8,30,100):
            x=rng.normal(size=n); y=2*x+5+rng.normal(size=n)
            v=np.linalg.lstsq(np.column_stack((x,np.ones(n))),y,rcond=None)[0]
            np.testing.assert_allclose(fit_ols(x,y),v,rtol=1e-10,atol=1e-10)
    def test_exact(self): self.assertEqual(fit_ols([-1,0,1],[1,3,5]),(2,3))
    def test_constant_x(self):
        with self.assertRaises(ValueError): fit_ols([1,1],[2,3])
    def test_bad_input(self):
        for x,y in (([1],[1]),([1,2],[1]),([1,float('nan')],[2,3])):
            with self.assertRaises(ValueError): fit_ols(x,y)
if __name__=='__main__': unittest.main(verbosity=2)
