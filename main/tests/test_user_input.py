import unittest
import textwrap
from datetime import datetime as real_datetime
from unittest.mock import patch

from ..backend.constants import WORKOUT_SESSIONS_TABLE_NAME
from ..backend.user_input import (
    EXAMPLE_USER_ID,
    UserInput,
    WorkoutSessionInput,
)


class UserInputTest(unittest.TestCase):

    @patch('builtins.input', return_value='Abdominal')
    def test_get_workout_type(self, mock_input):
        user_input = UserInput()
        result = user_input.get_workout_type()
        self.assertEqual(result, 'abdominal')

    @patch('builtins.input', return_value='  Crunches  ')
    def test_get_excercise(self, mock_input):
        user_input = UserInput()
        result = user_input.get_excercise()
        self.assertEqual(result, 'crunches')

    @patch('builtins.input', return_value='abc')
    def test_get_weight_invalid(self, mock_input):
        with self.assertRaises(ValueError):
            UserInput().get_weight()

    @patch('builtins.input', return_value='abc')
    def test_get_sets_invalid(self, mock_input):
        with self.assertRaises(ValueError):
            UserInput().get_sets()

    @patch('builtins.input', return_value='0')
    def test_get_sets_rejects_zero(self, mock_input):
        with self.assertRaises(ValueError):
            UserInput().get_sets()

    @patch('builtins.input', return_value='abc')
    def test_get_workout_duration_invalid(self, mock_input):
        with self.assertRaises(ValueError):
            UserInput().get_workout_duration()

    @patch('builtins.input', return_value='-5')
    def test_get_workout_duration_rejects_non_positive(self, mock_input):
        with self.assertRaises(ValueError):
            UserInput().get_workout_duration()

    @patch('builtins.input', return_value='abc')
    def test_get_reps_invalid(self, mock_input):
        with self.assertRaises(ValueError):
            UserInput().get_reps()

    @patch('builtins.input', return_value='0')
    def test_get_reps_rejects_zero(self, mock_input):
        with self.assertRaises(ValueError):
            UserInput().get_reps()

    @patch('main.backend.user_input.Databaseconnecter')
    def test_save_session_to_database(self, mock_db_factory):
        fake_timestamp = real_datetime(2024, 1, 1, 12, 0, 0)
        user_input = UserInput(
            db_factory=mock_db_factory,
            now_func=lambda: fake_timestamp, # Lambda allows us to create a small function that returns a fixed datetime
            db_filename='main/tests/test_database.ini',
        )
        session = WorkoutSessionInput(workout_type='running', duration_minutes=45.0)

        mock_connection = mock_db_factory.return_value.__enter__.return_value
        mock_connection.execute_fetch.return_value = [(123,)]

        result = user_input.save_session_to_database(session)

        expected_query = textwrap.dedent(
            f"""
            INSERT INTO {WORKOUT_SESSIONS_TABLE_NAME} (user_id, workout_type, workout_date, duration)
            VALUES (%s, %s, %s, %s)
            RETURNING workout_id;
            """
        ).strip()

        mock_connection.execute_fetch.assert_called_once()
        actual_query, actual_params = mock_connection.execute_fetch.call_args[0]
        self.assertEqual(textwrap.dedent(actual_query).strip(), expected_query)
        self.assertEqual(actual_params, (EXAMPLE_USER_ID, 'running', fake_timestamp, 45.0))
        self.assertEqual(result, 123)

    def test_save_session_uses_test_ini(self):
        fake_id = 456
        created = {}

        class FakeDB:
            def __init__(self, *_, filename, **__):
                self.filename = filename
                created['instance'] = self

            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

            def execute_fetch(self, query, vars=None):
                self.last_query = query
                self.last_vars = vars
                return [(fake_id,)]

        user_input = UserInput(
            db_factory=FakeDB,
            now_func=lambda: real_datetime(2024, 1, 1, 12, 0, 0),
            db_filename='main/tests/test_database.ini',
        )

        session = WorkoutSessionInput(workout_type='running', duration_minutes=30.0)
        result = user_input.save_session_to_database(session)

        self.assertEqual(result, fake_id)
        self.assertEqual(created['instance'].filename, 'main/tests/test_database.ini')
        self.assertIn('INSERT INTO', created['instance'].last_query)
        self.assertEqual(
            created['instance'].last_vars,
            (EXAMPLE_USER_ID, 'running', real_datetime(2024, 1, 1, 12, 0, 0), 30.0),
        )


if __name__ == '__main__':
    unittest.main()
