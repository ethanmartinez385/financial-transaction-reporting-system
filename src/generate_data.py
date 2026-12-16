# This program should generate 500 fictional financial transactions with the fields
# transaction_id,date,department,vendor,category,amount,status.
# The program should then write the list of dictionaries to a csv file.

from random import randint
from faker import Faker
import csv

# Defs
def financial_data_generator(x, departments, categories, statuses, transactions_list, fake):
    transactions_dictionary = {
        "transaction_id": f"TX-{x:04d}",
        "date": fake.date_this_year(),
        "department": fake.random_element(departments),
        "vendor": fake.company(),
        "category": fake.random_element(categories),
        "amount": fake.pydecimal(left_digits=(randint(3, 4)), right_digits=2, positive=True),
        "status": fake.random_element(statuses)
    }

    transactions_list.append(transactions_dictionary)

def main():
    fake = Faker()

    # Lists
    departments = [
        "Information Technology",
        "Finance",
        "Human Resources",
        "Operations",
        "Procurement",
        "Administration",
    ]
    categories = [
        "Software",
        "Hardware",
        "Office Supplies",
        "Travel",
        "Contract Services",
        "Maintenance",
        "Training",
    ]
    statuses = [
        "Paid",
        "Pending",
        "Failed",
    ]
    transactions_list = []

    for x in range(1,501):
        financial_data_generator(x, departments, categories, statuses, transactions_list, fake)

    with open("output.csv", "w", newline="") as f:
        writer = csv.DictWriter(f,fieldnames=transactions_list[0].keys())
        writer.writeheader()
        writer.writerows(transactions_list)
    print(f"Generated {len(transactions_list)} transactions")

if __name__ == "__main__":
    main()