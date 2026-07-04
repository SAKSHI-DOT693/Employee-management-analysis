import matplotlib.pyplot as plt
from src.data_loader import load_data

df = load_data()

# ----------------------------
# Chart 1 - Average Salary by Department
# ----------------------------
department_salary = df.groupby("Department")["Salary"].mean()

plt.figure(figsize=(7,5))
plt.bar(department_salary.index, department_salary.values)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.show()

# ----------------------------
# Chart 2 - Employee Count by Department
# ----------------------------
department_count = df["Department"].value_counts()

plt.figure(figsize=(7,5))
plt.bar(department_count.index, department_count.values)

plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.show()

# ----------------------------
# Chart 3 - Gender Distribution
# ----------------------------
gender = df["Gender"].value_counts()

plt.figure(figsize=(6,6))
plt.pie(
    gender.values,
    labels=gender.index,
    autopct="%1.1f%%"
)

plt.title("Gender Distribution")
plt.show()

# ----------------------------
# Chart 4 - Salary Distribution
# ----------------------------
plt.figure(figsize=(7,5))
plt.hist(df["Salary"], bins=5)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.show()

# ----------------------------
# Chart 5 - Performance Distribution
# ----------------------------
performance = df["Performance"].value_counts().sort_index()

plt.figure(figsize=(7,5))
plt.bar(performance.index.astype(str), performance.values)

plt.title("Performance Distribution")
plt.xlabel("Performance Rating")
plt.ylabel("Number of Employees")
plt.show()

city = df["City"].value_counts()

plt.figure(figsize=(7,5))
plt.bar(city.index, city.values)

plt.title("Employees by City")
plt.xlabel("City")
plt.ylabel("Number of Employees")

plt.show()