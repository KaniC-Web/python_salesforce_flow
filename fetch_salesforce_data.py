from simple_salesforce import Salesforce
import pandas as pd

sf = Salesforce(
    username='kanimozhichandrasekhar05874@agentforce.com',
    password='Kani"0516',
    security_token='n2TPuFhOhINpwp2geiGKLBNSa',
)

query = "SELECT Id, Name__c, Email__c, Phone__c, Status__c FROM Customer__c"
records = sf.query_all(query)['records']

for rec in records:
    rec.pop('attributes', None)

df = pd.DataFrame(records)
print("Fetched records:")
print(df)

def clean_email(email):
    return email.strip().lower() if email else email

def clean_phone(phone):
    if not phone:
        return phone
    return ''.join(filter(str.isdigit, phone))

df['Cleaned_Email'] = df['Email__c'].apply(clean_email)
df['Cleaned_Phone'] = df['Phone__c'].apply(clean_phone)

updates = []
for _, row in df.iterrows():
    update_rec = {}
    if row['Email__c'] != row['Cleaned_Email']:
        update_rec['Email__c'] = row['Cleaned_Email']
    if row['Phone__c'] != row['Cleaned_Phone']:
        update_rec['Phone__c'] = row['Cleaned_Phone']
    if update_rec:
        update_rec['Id'] = row['Id']
        updates.append(update_rec)

for rec in updates:
    record_id = rec.pop('Id')
    sf.Customer__c.update(record_id, rec)
    
print(f"Updated {len(updates)} records in Salesforce")
