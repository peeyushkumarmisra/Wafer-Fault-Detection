from pymongo.mongo_client import MongoClient
import pandas as pd
import os

# Uniform Resource Indentifier
uri = os.environ['MONGODB_URI']  # set this in your shell; never commit credentials

# Create a new client and connect to the server
client = MongoClient(uri)

# Creating database and collection names
DATABASE_NAME = 'wafer_data'
COLLECTION_NAME = 'wafer'

# Reading our .csv file
df = pd.read_csv(os.path.join('notebook', 'wafer.csv'))
df = df.drop('Unnamed: 0', axis=1)

# Convert DataFrame to list of dictionaries with column names as keys
record = df.to_dict(orient='records')

# Dumping the data into the database
client[DATABASE_NAME][COLLECTION_NAME].insert_many(record)
