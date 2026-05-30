def employee_details():
    emp_dict = {}
    app = int(input("Enter the number of employees: "))
    for i in range(app):
        name = input("Enter Employee name: ")
        value = int(input("Enter Employee number: "))
        emp_dict[name] = value
    return emp_dict
# Main Function
result = employee_details()
print("Employee Details:")
print(result)