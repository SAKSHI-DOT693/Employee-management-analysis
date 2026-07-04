from src.data_loader import load_data

df = load_data()

print("Employee Dataset")
print(df.head())

print("\nTotal Employees:", len(df))
print("Total Columns:", len(df.columns))
print("Columns:", df.columns.tolist())

print("\nSalary Statistics")
print("Average Salary:", df["Salary"].mean())
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary:", df["Salary"].min())
print("Median Salary:", df["Salary"].median())

print("\nDepartment Wise Average Salary")
department_salary = df.groupby("Department")["Salary"].mean()
print(department_salary)

print("\nHighest Paying Department")
print(department_salary.idxmax())

print("\nGender Distribution")
print(df["Gender"].value_counts())

print("\nCity Wise Employees")
print(df["City"].value_counts())

print("\nExperience Category")
print(df["Experience Category"].value_counts())

print("\nSalary Category")
print(df["Salary Category"].value_counts())

# print("\nPerformance Category")
# print(df["Performance Category"].value_counts())

print("\nTop 5 Highest Paid Employees")
print(df.nlargest(5, "Salary")[["Name", "Department", "Salary"]])

print("\nDepartment Wise Employee Count")
print(df["Department"].value_counts())

print("\nAverage Performance By Department")
print(df.groupby("Department")["Performance"].mean())

print("\nAverage Experience By Department")
print(df.groupby("Department")["Experience"].mean())

print("\nBusiness Insights")
print("Highest Paying Department:", department_salary.idxmax())
print("Average Company Salary:", round(df["Salary"].mean(), 2))
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary:", df["Salary"].min())
print("City with Maximum Employees:", df["City"].value_counts().idxmax())