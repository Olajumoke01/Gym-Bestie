from main.backend.sql_connection import Databaseconnecter
from main.backend.constants import SINGLE_EXERCISE_TABLE_NAME, WORKOUT_SESSIONS_TABLE_NAME
from datetime import datetime
from random import randint
EXAMPLE_USER_ID = 1  # Example user ID

class UserInput:
    
    '''
    This class takes in the uses inputs and saves this information into the database 
    '''
    
    @property 
    def get_workout_type(self):
        workout_type = input("Enter the type of workout (e.g., running, cycling, swimming): ")
        return workout_type.strip().lower() 
    
    @property 
    def get_excercise(self):
        excercise = input("Enter the specific exercise: ")
        return excercise.strip().lower()
        # To expand - it will be a choice from a list of excercises based on workout type.
    
    @property 
    def get_weight(self): 
        weight = float(input("If applicable, enter the weight used in kg "))
        return weight
    
    @property 
    def get_sets(self):
        sets = int(input("How many sets did you complete "))
        return sets
        
    @property
    def get_workpout_duration(self):
        duration = float(input("Enter the duration of the workout in minutes: "))
        return duration
    
    @property 
    def get_reps(self):
        reps = int(input("How many reps did you complete "))
        return reps
    
    def save_session_to_database(self):
        workout_query = f"""
        INSERT INTO {WORKOUT_SESSIONS_TABLE_NAME} (user_id, workout_type, workout_date, duration)
        VALUES ({EXAMPLE_USER_ID}, '{self.get_workout_type}', '{datetime.now()}', {self.get_workpout_duration})
        RETURNING workout_id;
        """
        with Databaseconnecter() as conn:
            workout_id = conn.execute_fetch(workout_query)
            workout_id = workout_id[0][0]
            print(f"Workout saved with ID: {workout_id}")
        return workout_id
            
    def save_to_database(self):
        exercise_query = f"""
        INSERT INTO {SINGLE_EXERCISE_TABLE_NAME} (exercise_id, workout_id, weight_used_kg, sets, reps_per_set)
        VALUES ({randint(1, 2900)}, {self.save_session_to_database() - 1}, {self.get_weight}, {self.get_sets}, {self.get_reps})
        """
        
        with Databaseconnecter() as conn:
            conn.execute_commit(exercise_query)
            print(f"excercise saved with ID")

          
          
if __name__ == "__main__": 
    test = UserInput()
    test.save_to_database()
