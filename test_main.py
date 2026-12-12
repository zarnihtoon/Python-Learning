import unittest
from main import calculate_total, get_grade

class TestProject(unittest.TestCase):
    def test_calculate(self):
        
        self.assertEqual(calculate_total(200,5), 1000)
    def test_grade_A(self):
        self.assertEqual(get_grade(95), "A")

    def test_grade_B(self):
        self.assertEqual(get_grade(85), "B")

    def test_grade_C(self):

        self.assertEqual(get_grade(75), "C")

    def test_grade_F(self):
        self.asserEqual(get_grade(50), "F")

if __name__== "___main__":
    unittest.main()
