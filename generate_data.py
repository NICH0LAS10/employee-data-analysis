# Employee data

import pandas as pd
import random

random.seed(42)

departments = ["IT", "Finance", "HR", "Marketing", "Operations", "Sales", "Admin"]
locations = ["Lagos", "Abuja", "Port Harcourt", "Kano", "Ibadan"]
status_list = ["Active", "Active", "Active", "Resigned", "Terminated"]
gender_list = ["Male", "Female"]

roles = {
    "IT": ["Network Engineer", "Data Analyst", "IT Support"],
    "Finance": ["Accountant", "Financial Analyst", "Auditor"],
    "HR": ["HR Manager", "Recruiter", "Training Coordinator"],
    "Marketing": ["Marketing Manager", "Content Creator", "SEO Specialist"],
    "Operations": [
        "Operations Manager",
        "Logistics Coordinator",
        "Supply Chain Analyst",
    ],
    "Sales": ["Sales Manager", "Sales Representative", "Account Executive"],
    "Admin": ["Office Manager", "Administrative Assistant", "Receptionist"],
}

first_names = [
    "Chidi",
    "Amaka",
    "Tunde",
    "Ngozi",
    "Emeka",
    "Fatima",
    "Yusuf",
    "Aisha",
    "Seun",
    "Bola",
    "Kemi",
    "Olu",
    "Ifeanyi",
    "Zainab",
    "Dayo",
    "Chisom",
    "Adaeze",
    "Musa",
]
last_names = [
    "Okafor",
    "Adeyemi",
    "Bello",
    "Ibrahim",
    "Nwachukwu",
    "Abubakar",
    "Eze",
    "Fashola",
    "Okonkwo",
    "Suleiman",
    "Okeke",
    "Adeleke",
    "Usman",
    "Chukwu",
    "Olawale",
]

rows = []

for i in range(1, 201):

    dept = random.choice(departments)
    gender = random.choice(gender_list)
    fname = random.choice(first_names)
    lname = random.choice(last_names)
    name = f"{fname} {lname}"
    role = random.choice(roles[dept])
    loc = random.choice(locations)
    age = random.randint(22, 55)
    yrs = random.randint(0, 15)
    salary = random.randint(80000, 600000)
    rating = round(random.uniform(1.0, 5.0), 1)
    status = random.choice(status_list)

    # inject some missing values
    if random.random() < 0.06:
        salary = None
    if random.random() < 0.05:
        age = None
    if random.random() < 0.04:
        name = name.upper()
    if random.random() < 0.06:
        rating = None
    if random.random() < 0.06:
        loc = " " + loc
    if i % 50 == 0:
        rows.append(rows[-1].copy())

    # building the row

    rows.append(
        {
            "EmployeeID": f"EMP{i:03d}",
            "Name": name,
            "gender": gender,
            "age": age,
            "Department": dept,
            "Role": role,
            "Location": loc,
            "YearsAtCompany": yrs,
            "salary": salary,
            "PerformanceRating": rating,
            "Status": status,
        }
    )


df = pd.DataFrame(rows)
df.to_csv("data/employees.csv", index=False)
print(f"Dataset generated - {len(df)} rows saved to data/employees.csv")
