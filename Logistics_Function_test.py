import unittest
from Logistics_Function import *

class Logistic_File_Test(unittest.TestCase):
	def test_less_than_50_deliveries(self):
		expected = 9000
		actual = calculate_rider_wage(25)

		self.assertEqual(actual,expected)

	def test_greater_than_50_and_less_than_59_deliveries(self):
		expected = 16800 
		actual = calculate_rider_wage(59)

		self.assertEqual(actual,expected)


	def test_greater_than_60_and_less_than_69_deliveries(self):
		expected = 22250
		actual = calculate_rider_wage(69)
		
		self.assertEqual(actual,expected)

	
	def test_greater_than_70_deliveries(self):
		expected = 45000
		actual = calculate_rider_wage(80)
		
		self.assertEqual(actual,expected)




