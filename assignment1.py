#Employee Mangement System
dic={101:{'name':'Bhavi','age':34,'department':'HR','salary':5000}}

def add_employee():
    emp_id=input("enter the emp_id")
    if emp_id in dic:
        input("enter the new emp_id")
    else:
        dic[emp_id]={
        'name':input("enter the name"),
        'age':input("enter the age"),
        'department':input("enter the department"),
        'salary':input("enter the salary")
        }               

def view_employee():
    if not dic:
     print("employee not available")
    else:
        print("ID Name Age Department Salary")
    for emp_id, details in dic.items():
       print(emp_id, details['name'], details['age'], details['department'], details['salary'])

def search_employee():
    if not dic:
      print("employee not available")
      return
    emp_id = input("enter the ID to search")
    if emp_id in dic:
      
      details = dic[emp_id]
      print("Employee found:")
      print(f"ID: {emp_id}")
      print(f"Name: {details['name']}")
      print(f"Age: {details['age']}")
      print(f"Department: {details['department']}")
      print(f"Salary: {details['salary']}")
    else:
        print("employee not found")   


while True:
    value=input("enter the value")
    if value=='1':
      add_employee()
    elif value=='2':
        view_employee()
    elif value=='3':
         search_employee()
    elif value=='exit':
         break
    else:
        print("invalid")
               



