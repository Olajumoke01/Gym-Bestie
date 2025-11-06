from main.backend.sql_connection import Databaseconnecter
import unittest
import pytest

DATABASE = 'test_gym_data'

query_1 = f"SELECT * FROM {DATABASE} where id > 50"

query = f"""
INSERT INTO {DATABASE} (id, title, description, type, body_part, equipment, level, rating, rating_desc )
VALUES (4, 'test workout', 'this is a test workout', 'strength', 'chest', 'body weight', 'beginner', 4.5, 'great workout');
"""

with Databaseconnecter(filename='test_database.ini') as dc:
    result = dc.execute_fetch(query_1)
    insert = dc.execute_commit(query)
    print(result)


