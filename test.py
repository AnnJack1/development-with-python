# added an import statement to import the Fraction type from the fractions module in the standard library
from fractions import Fraction


# writing first python test
import unittest

from my_sum import sum

class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)

    def test_list_fraction(self):
        """
        Test that it can sum a list of fractions
        """
        data = [Fraction(1, 4), Fraction(1, 4), Fraction(2, 5)]
        result = sum(data)
        self.assertEqual(result, 1)




if __name__ == "__main__":
    unittest.main()



# executing python Test Runners

if __name__ == "__main__":
    unittest.main()



# The test results shows that only one test passed and the other test failed. The first test passed because the integers added up to 6. 
# The second test failed because the fractions added up to 9/10 instead of 1.