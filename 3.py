class Details:
    def getName(self):
        self.name = input("Enter name: ")

    def getAge(self):
        self.age = input("Enter age: ")


class Employee(Details):
    def getEmployeeDetails(self):
        self.employee_id = input("Enter employee ID: ")
        self.department = input("Enter department: ")
        print("\nEmployee Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)


class Patient(Details):
    def getPatientDetails(self):
        self.patient_id = input("Enter patient ID: ")
        self.disease = input("Enter disease: ")
        print("\nPatient Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Patient ID:", self.patient_id)
        print("Disease:", self.disease)


e = Employee()
print("Enter Employee Details")
e.getName()
e.getAge()
e.getEmployeeDetails()

p = Patient()
print("\nEnter Patient Details")
p.getName()
p.getAge()
p.getPatientDetails()