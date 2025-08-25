import pandas as pd
from faker import Faker
import random

fake = Faker()
def generate_customer_data(num_records=1000):
    data = []

    for i in range(num_records):
        name = fake.name()

        # Randomly leave email blank or generate duplicate
        if i % 10 == 0:
            email = ""  # Missing email
        elif i % 15 == 0:
            email = "duplicate@example.com"  # Duplicate email
        else:
            email = fake.email()

        # Phone errors: sometimes invalid format
        if i % 7 == 0:
            phone = "abc1234567"  # Invalid format
        else:
            phone = fake.phone_number()

        # Region: valid but sometimes left empty
        region = fake.state() if i % 5 != 0 else ""

        # Created date: mix of recent and old
        created_date = fake.date_between(start_date='-2y', end_date='today')

        # Status: leave empty randomly
        status = random.choice(['Active', 'Inactive', ''])  # Some records have blank status

        data.append({
            "Name__c": name,
            "Email__c": email,
            "Phone__c": phone,
            "Region__c": region,
            "Created_Date__c": created_date,
            "Status__c": status
        })

    return data


import csv

# Generate 1000 records with errors
customers = generate_customer_data(num_records=1000)

# Export to CSV file
with open('bad_customer_data.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=["Name__c", "Email__c", "Phone__c", "Region__c", "Created_Date__c", "Status__c"])
    writer.writeheader()
    writer.writerows(customers)

print("CSV file 'bad_customer_data.csv'")