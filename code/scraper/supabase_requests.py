# os library to access environment variables
import os
# psycopg2 to connect to postgres database
import psycopg2
from psycopg2 import sql


class StatsDatabase:
    def run_query(self, query, data):
        # using environment variable to hold password for cybersecurity purposes
        password_database = os.getenv("supabase_password")
        try:
            # connection attempt
            connection = psycopg2.connect(user="postgres.cehzitsyhddibmaaivwm", password=password_database,
                                          host="aws-0-us-west-1.pooler.supabase.com", port=6543, dbname="postgres")
            # cursor
            cursor = connection.cursor()
            # testing to see if data can be found
            # number_of_parms = len(data)
            print(data)
            cursor.execute(sql.SQL(query), data)
            connection.commit()
            record = cursor.execute("select * from team_offense;")
            print(record)
        except psycopg2.error as error:
            print(f"Error: {error}")
        finally:
            # close connection
            connection.close()


    def add_data(self, table_list):
        for index, item in enumerate(table_list):
            # inserting values into the team offense table
            if item == "Team Offense Table":
                # iterate over 32 rows of data
                j = index + 1
                while j < (index + 33):
                    values = table_list[j].split(",")
                    insert_query = """INSERT INTO team_offense (Rk, Tm, G, PF, Yds, Ply, Y/P, TO, FL, 1stD, passing_Cmp, 
                    passing_Att, passing_Yds, passing_TD, passing_Int, passing_NY/A, passing_1stD, rushing_Att,
                    rushing_Yds, rushing_TD, rushing_Y/A, rushing_1stD, Pen, penalties_Yds, 1stPy, Sc%,
                    TO%, EXP) Values (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 
                    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);"""

                    insert_query_experimenting = """INSERT INTO team_offense Values (%s, %s, %s, %s, %s, 
                    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 
                    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);"""
                    tuple_values = tuple(values)
                    self.run_query(insert_query_experimenting, tuple_values)
                    j += 1


