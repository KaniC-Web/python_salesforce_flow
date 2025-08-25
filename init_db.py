import sqlite3
import pandas as pd

# Load clean customer data CSV
df = pd.read_csv('clean_customer_data.csv')

# Rename 'Customer_ID__c' to 'Customer_ID' if needed for consistency
if 'Customer_ID__c' in df.columns:
    df.rename(columns={'Customer_ID__c': 'Customer_ID'}, inplace=True)

# Connect to SQLite database (creates if it doesn't exist)
conn = sqlite3.connect('downstream.db')
cursor = conn.cursor()

# Drop table if it exists (to reset the data)
cursor.execute('DROP TABLE IF EXISTS customers')

# Create new table
cursor.execute('''
CREATE TABLE customers (
    Customer_ID TEXT PRIMARY KEY,
    Name TEXT,
    Email TEXT,
    Phone TEXT,
    Status TEXT
)
''')

# Insert each row from DataFrame into the database
for _, row in df.iterrows():
    cursor.execute('''
    INSERT INTO customers (Customer_ID, Name, Email, Phone, Status)
    VALUES (?, ?, ?, ?, ?)
    ''', (
        row['Customer_ID'],
        row['Name__c'],
        row['Email__c'],
        row['Phone__c'],
        row['Status__c']
    ))

# Commit and close
conn.commit()
conn.close()

print("Clean customer data has been loaded into downstream.db successfully.")
