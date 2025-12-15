import requests
import json
import pandas as pd
from dotenv import load_dotenv
import os
from sqlalchemy import create_engine, text

load_dotenv()

base_url = os.getenv("PUBLIC_API")
headers = {'X-Auth-Token': os.getenv("PUBLIC_API_TOKEN")}


def normalizeData(data):
    df = pd.json_normalize(data)
    df = df[['position', 'team.id', 'team.name',
             'playedGames', 'points', 'goalDifference', 'team.crest']]
    return df


def getPLStandings():
    response = requests.get(base_url+'/PL/standings', headers=headers)
    res = response.json()['standings'][0]['table']
    df = normalizeData(res)
    return df


def getPDStandings():
    response = requests.get(base_url+'/PD/standings', headers=headers)
    res = response.json()['standings'][0]['table']
    df = normalizeData(res)
    return df


def getSAStandings():
    response = requests.get(base_url+'/SA/standings', headers=headers)
    res = response.json()['standings'][0]['table']
    df = normalizeData(res)
    return df


def getBLStandings():
    response = requests.get(base_url+'/BL1/standings', headers=headers)
    res = response.json()['standings'][0]['table']
    df = normalizeData(res)
    return df


plDF = getPLStandings()
pdDF = getPDStandings()
saDF = getSAStandings()
blDF = getBLStandings()

# ✅ Step 1: Combine them (stack vertically)
combined_df = pd.concat([plDF, pdDF, saDF, blDF], ignore_index=True)

# ✅ Step 2: Sort by 'points' (descending)
sorted_df = combined_df.sort_values(by='points', ascending=False)

# ✅ Step 3: Reset index after sorting
sorted_df = sorted_df.reset_index(drop=True)

# Rename columns for better readability
sorted_df.columns = ['League Position', 'Team ID',
                     'Team Name', 'Games Played', 'Points', 'Goal Difference', 'Team Crest']

sorted_df.insert(0, 'Position', sorted_df.index + 1)

# Connect to SQLite database (or create it if it doesn't exist)
engine = create_engine(
    os.getenv("DATABASE"), echo=False)

# 3. Define your table name
table_name = os.getenv("DATABASE_TABLE")

# 4. Write the DataFrame to the SQL table
try:
    # 'name=table_name': The name of the SQL table to create/use.
    # 'con=engine': The SQLAlchemy engine to connect to the database.
    # 'if_exists='replace'': If the table already exists, drop it and create a new one.
    #     Other options: 'fail' (raise an error), 'append' (add data to existing table).
    # 'index=False': Do not write the DataFrame's index (0, 1, 2...) as a column in the SQL table.
    sorted_df.to_sql(name=table_name, con=engine,
                     if_exists='replace', index=False)

    print(f"Successfully wrote DataFrame to table '{table_name}'.\n")

    # 5. (Optional) Verify the data was written by reading it back
    print(f"--- Verifying data from '{table_name}' table ---")

    # You can read the data back using pandas
    df_from_sql = pd.read_sql_table(table_name, con=engine)

    print("Data read back into DataFrame:")
    print(df_from_sql)

    # Or you can use a raw SQL query
    # with engine.connect() as connection:
    #     result = connection.execute(text(f"SELECT * FROM {table_name}"))
    #     print("\nData read back with raw SQL:")
    #     for row in result:
    #         print(row)

except Exception as e:
    print(f"An error occurred: {e}")
