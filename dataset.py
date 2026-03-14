import pandas as pd
from faker import Faker
import random

# use Indian locale for names
fake = Faker('en_IN')

rows = 60

age_group = ["18-25","26-35","36-45","46-55","55+"]
gender = ["Male","Female","Prefer not to say"]

education = ["Diploma","Undergraduate","Postgraduate","Doctorate"]

occupation = [
"Student","Salaried employee","Self-employed",
"Business owner","Retired","Degree"
]

income_range = [
"Below 25000",
"25000-50000",
"50000-100000",
"Above 100000"
]

banks = [
"SBI","HDFC Bank","ICICI Bank",
"Axis Bank","Canara Bank","Indian Bank",
"Union Bank","Kotak Mahindra Bank"
]

bank_accounts = ["1","2","3+"]

account_type = [
"Savings account",
"Current account",
"Salary account"
]

balance_range = [
"Below 10000",
"10000-50000",
"50000-200000",
"Above 200000"
]

banking_products = [
"Debit card",
"Credit card",
"Personal loan",
"Home loan",
"Fixed deposit",
"Mutual funds",
"Insurance"
]

credit_cards = ["0","1","2","3+"]

loan_type = [
"None",
"Personal loan",
"Home loan",
"Vehicle loan",
"Education loan"
]

digital_services = [
"Mobile banking",
"Net banking",
"UPI payments",
"ATM withdrawals"
]

transaction_frequency = [
"Daily",
"Weekly",
"Monthly",
"Rarely"
]

payment_method = [
"UPI",
"Debit card",
"Credit card",
"Cash withdrawal"
]

atm_usage = [
"Weekly",
"Monthly",
"Rarely",
"Never"
]

online_banking_usage = [
"Daily",
"Weekly",
"Monthly",
"Rarely"
]

transactions_last_month = [
"1-5",
"6-10",
"11-20",
"20+"
]

avg_transaction_value = [
"Below 500",
"500-2000",
"2000-10000",
"Above 10000"
]

satisfaction = [1,2,3,4,5]

recommend_bank = ["Yes","No"]

# restrict cities to Tamil Nadu and Karnataka
tn_ka_cities = [
    "Chennai","Madurai","Coimbatore","Salem","Tiruchirappalli",
    "Tirunelveli","Vellore","Erode","Thoothukudi","Nagercoil",
    "Tiruppur","Karur","Kanchipuram","Dindigul","Ooty",
    "Kanyakumari","Tuticorin","Kovilpatti","Ramanathapuram","Virudhunagar",
    "Bengaluru","Mysuru","Mangaluru","Hubballi","Belagavi",
    "Ballari","Davangere","Tumakuru","Shivamogga","Udupi",
    "Hassan","Chikkamagaluru","Haveri","Bidar","Raichur",
    "Bijapur","Gulbarga","Chitradurga","Shimoga","Bellary"
]

data = []

import datetime

for i in range(rows):
    # generate a datetime within yesterday, today, or tomorrow
    dt = fake.date_time_between(start_date='-1d', end_date='+1d')
    # format like 3/11/2026 23:18:13
    ts = dt.strftime("%m/%d/%Y %H:%M:%S" )

    record = {
        "Timestamp": ts,
        "Name": fake.name(),

        # Demographics
        "age_group": random.choice(age_group),
        "gender": random.choice(gender),
        "city": random.choice(tn_ka_cities),
        "education_level": random.choice(education),
        "occupation": random.choice(occupation),
        "monthly_income": random.choice(income_range),

        # Banking profile
        "number_of_bank_accounts": random.choice(bank_accounts),
        "primary_account_type": random.choice(account_type),
        "account_balance_range": random.choice(balance_range),

        # Product usage
        "Bank": random.choice(banks),
        "banking_product_used": random.choice(banking_products),
        "number_of_credit_cards": random.choice(credit_cards),
        "has_loan": random.choice(["Yes","No"]),
        "loan_type": random.choice(loan_type),
        "uses_digital_banking": random.choice(["Yes","No"]),
        "digital_services_used": random.choice(digital_services),

        # Transaction behaviour
        "transaction_frequency": random.choice(transaction_frequency),
        "preferred_payment_method": random.choice(payment_method),
        "atm_withdrawal_frequency": random.choice(atm_usage),
        "online_banking_usage": random.choice(online_banking_usage),
        "transactions_last_month": random.choice(transactions_last_month),
        "average_transaction_value": random.choice(avg_transaction_value),

        # Satisfaction
        "bank_service_satisfaction": random.choice(satisfaction),
        "recommend_bank": random.choice(recommend_bank)
    }

    data.append(record)

df = pd.DataFrame(data)

df.to_csv("banking_survey_dataset1.csv", index=False)

print(f"Synthetic dataset with {rows} responses generated successfully")