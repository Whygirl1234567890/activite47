class Person(object):

    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber

    def display(self):
        print("Name:", self.name)
        print("ID Number:", self.idnumber)

class Employee(Person):
    def __init__(self, name, idnumber, salary, post):
        Person.__init__(self, name, idnumber)
        self.salary = salary
        self.post = post

    def display_employee(self):
        self.display()
        print("Salary:", self.salary)
        print("Post:", self.post)

emp = Employee("John", 101, 50000, "Software Engineer")

emp.display_employee()
