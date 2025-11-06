import unittest
import textwrap
from datetime import datetime as real_datetime
from unittest.mock import patch, PropertyMock
from ..backend.user_input import UserInput, EXAMPLE_USER_ID
from ..backend.constants import WORKOUT_SESSIONS_TABLE_NAME

class UserInputTest(unittest.TestCase):
    
    def setUp(self):
        self.user_input = UserInput()
    
    @patch('builtins.input', return_value='abdominal')
    def test_get_workout_type(self, mock_input):
        result = self.user_input.get_workout_type
        self.assertEqual(result, 'abdominal')
        self.assertTrue(result.islower())
        
    @patch('builtins.input', return_value='crunches') ## builtins.input mocks the built in input function :)
    def test_get_excercise(self, mock_input):
        result = self.user_input.get_excercise
        self.assertEqual(result, 'crunches')
        self.assertTrue(result.islower())
        
    @patch('builtins.input', return_value = 'abc')
    def test_get_weight_invalid(self, mock_input):
        with self.assertRaises(ValueError):
            self.user_input.get_weight
    
    @patch('builtins.input', return_value='abc')
    def test_get_sets(self, mock_input):
        with self.assertRaises(ValueError):
            self.user_input.get_sets
    
    @patch('builtins.input', return_value='abc')
    def test_get_reps(self, mock_input):
        with self.assertRaises(ValueError):
            self.user_input.get_reps
            

if __name__ == '__main__':
    unittest.main()
