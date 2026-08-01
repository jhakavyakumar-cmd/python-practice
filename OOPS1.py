class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_employee(self):
        print(self.name)
        print(self.salary)

class manager(Employee):
    def __init__(self, name, salary, dept, team_size):
        super().__init__(name, salary)
        self.dept = dept
        self.team_size = team_size
    def show_manager(self):
        print(self.dept)
        print(self.team_size)

    def is_large_team(self):
        if self.team_size >= 10:
            print("Large team")
        else:
            print("small team")
m1 = manager("KKJ", 100000, "Cybersecurity", 15)

m1.show_employee()
m1.show_manager()
m1.is_large_team()

    


                   
            


   

            

        
       



