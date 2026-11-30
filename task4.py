
import pandas as pd

df = pd.DataFrame ({
    "Name": ["Ali", "Leyla", "Murad","Ali", "Aysel", "Leyla","Murad", "Aysel", "Ali"],
    "Project": ["Website", "Mobile App", "Website","AI Chatbot", "Mobile App", "Website","AI Chatbot", "Website", "Mobile App"],
    "Hours": [12, 18, 15, 20, 10, 14, 22, 16, 8]
})


print("DataFrame: ")
print(df)

print("\nTotal hours for each employee: ")
employee_hours = df.groupby("Name")["Hours"].sum()
print(employee_hours)

print("\nTotal hours for each project: ")
project_hours = df.groupby("Project")["Hours"].sum()
print(project_hours)

print("\nEmployee with the most hours: ")
top_employee = employee_hours.idxmax()
top_hours = employee_hours.max()

print(f"{top_employee}: {top_hours} hours")
