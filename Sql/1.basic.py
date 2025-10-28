import pandas as pd
from google.cloud import bigquery
from google.oauth2 import service_account

key_path = r"E:\Dont Delete\Creds (Dont Delete)\googlebq.json"
creds = service_account.Credentials.from_service_account_file(key_path)
client = bigquery.Client(credentials=creds, project=creds.project_id)

# Triple quotes properly closed and table uses backticks
query = """
SELECT *
FROM `bigquery-public-data.iowa_liquor_sales.sales`
LIMIT 100
"""

df = client.query(query).to_dataframe()
print(df.head())
