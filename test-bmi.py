import unittest
from bmi import calculate_bmi, get_category

class TestBMI(unittest.TestCase):

    def setUp(self):
        print("Setting up test...")

    def tearDown(self):
        print("Test finished.\n")

    def test_bmi_calculation_multiple_cases(self):
        test_cases = [
            # (weight, height, expected_bmi, expected_category)
            (50, 1.60, "Normal"),
            (45, 1.70, "Underweight"),
            (70, 1.75, "Normal"),
            (85, 1.75, "Overweight"),
            (100, 1.60, "Obese"),
        ]

        for weight, height, expected_category in test_cases:
            bmi = calculate_bmi(weight, height)

            # check category only
            self.assertEqual(get_category(bmi), expected_category)

    def test_specific_bmi_value(self):
        bmi = calculate_bmi(70, 1.75)
        self.assertAlmostEqual(bmi, 22.86, places=2)

if __name__ == "__main__":
    unittest.main()