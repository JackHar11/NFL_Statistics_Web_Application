# os library to access environment variables
import os
# psycopg2 to connect to postgres database
import psycopg2
from psycopg2 import sql
# sqlalchemy to provide an abstraction layer to psycopg2. Additionally, works better with data frames
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
# importing pandas for DataFrame insert
import pandas as pd

class StatsDatabase:
    # engine is a static variable that will hold the sqlalchemy engine
    engine = None
    def __init__(self):
        """
        Constructor calls a method to connect to supabase
        """
        self.connect_to_supabase_database()

    def connect_to_supabase_database(self):
        """
        Method connects to the postgresql database
        :return: void
        """
        # Using environment variable to hold password for cybersecurity purposes
        password_database = os.getenv("supabase_password")
        try:
            # connection = psycopg2.connect(user="postgres.cehzitsyhddibmaaivwm", password=password_database,
            #                               host="aws-0-us-west-1.pooler.supabase.com", port=6543, dbname="postgres")

            if StatsDatabase.engine is None:
                StatsDatabase.engine = create_engine(f"postgresql://postgres.cehzitsyhddibmaaivwm:{password_database}@aws-0-us-west-1.pooler.supabase.com:6543/postgres")

            print("Connection Successful")
        except SQLAlchemyError as e:
            print(f"Error: {e}")

    def insert_into_database(self, df):
        """
        This method takes in a DataFrame and inserts it into a database
        :param self:
        :param df: DataFrame to insert
        :return: None
        """
        try:
            df.to_sql('game_results', con=StatsDatabase.engine, if_exists='append', index=False)

        except SQLAlchemyError as e:
            print(f"Error: {e}")

