import unittest
from acc import decide, following_distance


class TestDecisions(unittest.TestCase):
    def test_detection_sequence(self):
        self.assertEqual([decide(25,28,20,seen,gap).mode for seen,gap in
                          [(False,0),(True,100),(True,3),(False,3)]],
                         ["Cruise","Follow/far","Braking","Cruise"])

    def test_cruise(self):
        for v, flags in [(25,(1,0)), (30,(0,1)), (28,(0,0))]:
            self.assertEqual(decide(v,28,20,False,0)[1:3], flags)

    def test_closing_gap(self):
        self.assertEqual(following_distance(25,20), 78.125)
        self.assertEqual(following_distance(25,30), 75)
        self.assertEqual([decide(25,28,20,True,d)[1:] for d in (100,80,50,3)],
                         [(1,0,0,0),(1,0,0,0),(0,1,0,0),(0,1,1,1)])

    def test_boundaries(self):
        for gap, mode in [(5,"Braking"), (5.001,"Follow/near"),
                          (78.125,"Follow/near"), (78.126,"Follow/far")]:
            self.assertEqual(decide(25,28,20,True,gap).mode, mode)

    def test_combined(self):
        rows = [(25,False,0),(25,True,100),(30,True,150),(25,True,50),
                (30,False,0),(28,False,0),(28,True,100),(25,True,100),
                (25,True,3),(25,False,0),(30,False,0)]
        sequence = [decide(v,28,20,seen,gap) for v,seen,gap in rows]
        self.assertEqual([r.mode for r in sequence],
            ["Cruise","Follow/far","Follow/far","Follow/near","Cruise",
             "Cruise","Follow/far","Follow/far","Braking","Cruise","Cruise"])
        self.assertTrue(all(any(r[i] for r in sequence) for i in range(1,5)))
        self.assertFalse(any(r.accelerate and r.decelerate for r in sequence))


if __name__ == "__main__":
    unittest.main()
