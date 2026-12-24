class University:
    def __init__(self, name, address, email, phoneNumber):
        self.name = name
        self.address = address
        self.email = email
        self.phoneNumber = phoneNumber
        self.faculties = []
        self.director = None
    
    def facultyFound(self, name):
        for faculty in self.faculties:
            if faculty.name == name:
                return faculty
        return None
        
    def addFaculty(self):
        name = input("Enter Faculty Name to add: ")
        faculty = Faculty(name)
        self.faculties.append(faculty)
        print(f"Faculty Added: {name}.")
    
    def removeFaculty(self):
        name = input("Enter Faculty Name to Remove: ")
        faculty = self.facultyFound(name)
        if faculty:
            self.faculties.remove(faculty)
            print(f"Faculty Removed: {name}.")
        else:
            print(f"Faculty not found.")
    
    def setUniversityDirector(self):
        directorName = input("Enter University Director Name: ")
        email = input("Enter Director Email: ")
        phoneNumber = input("Enter Director Phone Number: ")
        self.director = UniversityDirector(directorName, email, phoneNumber)
        print(f"University Director set: {directorName}")

        
class Faculty:
    def __init__(self, name):
        self.name = name
        self.departments = []
        self.director = None
    
    def departmentFound(self, name):
        for department in self.departments:
            if department.name == name:
                return department
        return None
        
    def addDepartment(self):
        departmentName = input("Enter Department Name: ")
        department = Department(departmentName)
        self.departments.append(department)
        print(f"Added Department: {departmentName} to Faculty: {self.name}")
    
    def removeDepartment(self):
        departmentName = input("Enter Department Name to Remove: ")
        department = self.departmentFound(departmentName)
        if department:
            self.departments.remove(department)
            print(f"Removed Department: {departmentName} from Faculty: {self.name}")
        else:
            print("Department not found.")
    
    def setFacultyDirector(self):
        directorName = input("Enter Faculty Director Name: ")
        email = input("Enter Director Email: ")
        phoneNumber = input("Enter Director Phone Number: ")
        self.director = FacultyDirector(directorName, email, phoneNumber)
        print(f"Set Faculty Director: {directorName} for Faculty: {self.name}")

        
class Department:
    def __init__(self, name):
        self.name = name
        self.years = []
        self.chief = None
    
    def yearFound(self, name):
        for year in self.years:
            if year.name == name:
                return year
        return None
        
    def addYear(self):
        yearName = input("Enter Year Name: ")
        year = Year(yearName)
        self.years.append(year)
        print(f"Added Year: {yearName} to Department: {self.name}")
            
    def findNextYear(self, currentYear):
        currentIndex = self.years.index(currentYear)
        if currentIndex + 1 < len(self.years):
            return self.years[currentIndex + 1]
        return None
    
    def setDepartmentChief(self):
        chiefName = input("Enter Department Chief Name: ")
        email = input("Enter Chief Email: ")
        phoneNumber = input("Enter Chief Phone Number: ")
        self.chief = DepartmentChief(chiefName, email, phoneNumber)
        print(f"Set Department Chief: {chiefName} for Department: {self.name}")


class Year:
    def __init__(self, name):
        self.name = name
        self.students = []
        self.modules = []
        self.marks = {}
        
    def addStudent(self, student):
        self.students.append(student)
        print(f"Added Student: {student.name} to Year: {self.name}")
                  
    def removeStudent(self, student):
        self.students.remove(student)
        
    def sendStudentToNextYear(self, department):
        studentName = input("Enter Student Name: ")
        student = None
        for s in self.students:
            if s.name == studentName:
                student = s
                break
        if student:
            nextYear = department.findNextYear(self)
            if nextYear:
                self.removeStudent(student)
                nextYear.addStudent(student)
                print(f"Moved Student: {studentName} to next year.")
            else:
                print("Next year not found.")
        else:
            print("Student not found in this year.")
    

class Student:
    def __init__(self, name, address, phoneNumber, email):
        self.name = name
        self.address = address
        self.phoneNumber = phoneNumber
        self.email = email
        self.notes = []


class UniversityDirector:
    def __init__(self, name, email, phoneNumber):
        self.name = name
        self.email = email
        self.phoneNumber = phoneNumber

        
class FacultyDirector:
    def __init__(self, name, email, phoneNumber):
        self.name = name
        self.email = email
        self.phoneNumber = phoneNumber

        
class DepartmentChief:
    def __init__(self, name, email, phoneNumber):
        self.name = name
        self.email = email
        self.phoneNumber = phoneNumber
        
    def calculateMarks(self, year):
        for student in year.students:
            totalMarks = 0.0
            totalCoefs = 0
            for note in student.notes:
                totalMarks += (note.value * note.module.coef)
                totalCoefs += note.module.coef
            if totalCoefs != 0:
                year.marks[student.name] = totalMarks / totalCoefs
            else:
                year.marks[student.name] = 0.0
        

class Module:
    def __init__(self, name, coef):
        self.name = name
        self.coef = coef
        
        
class Note:
    def __init__(self, value, module):
        self.value = value
        self.module = module
    

################# Main Program ########################

university = University("Mouloud Mameri", "Tizi Ouzou", "mouloudmameri@university.dz", "+2137483032")
while True:
    print("\nUniversity Management System")
    print("1. Add Faculty")
    print("2. Remove Faculty")
    print("3. Add Department to Faculty")
    print("4. Remove Department from Faculty")
    print("5. Add Year to Department")
    print("6. Add Student to Year")
    print("7. Move Student to Next Year")
    print("8. Set University Director")
    print("9. Set Faculty Director")
    print("10. Set Department Chief")
    print("11. Calculate Marks for Year")
    print("12. Exit")
        
    choice = input("Enter your choice: ")
        
    if choice == '1':
        university.addFaculty()
        
    elif choice == '2':
        university.removeFaculty()
        
    elif choice == '3':
        facultyName = input("Enter Faculty Name: ")
        faculty = university.facultyFound(facultyName)
        if faculty:
            faculty.addDepartment()
        else:
            print("Faculty not found.")
        
    elif choice == '4':
        facultyName = input("Enter Faculty Name: ")
        faculty = university.facultyFound(facultyName)
        if faculty:
            faculty.removeDepartment()
        else:
            print("Faculty not found.")
        
    elif choice == '5':
        facultyName = input("Enter Faculty Name: ")
        faculty = university.facultyFound(facultyName)
        if faculty:
            departmentName = input("Enter Department Name: ")
            department = faculty.departmentFound(departmentName)
            if department:
                department.addYear()
            else:
                print("Department not found.")
        else:
            print("Faculty not found.")
        
    elif choice == '6':
        facultyName = input("Enter Faculty Name: ")
        faculty = university.facultyFound(facultyName)
        if faculty:
            departmentName = input("Enter Department Name: ")
            department = faculty.departmentFound(departmentName)
            if department:
                yearName = input("Enter Year Name: ")
                year = department.yearFound(yearName)
                if year:
                    studentName = input("Enter Student Name: ")
                    student = Student(studentName, "", "", "")
                    year.addStudent(student)
                else:
                    print("Year not found.")
            else:
                print("Department not found.")
        else:
            print("Faculty not found.")
        
    elif choice == '7':
        facultyName = input("Enter Faculty Name: ")
        faculty = university.facultyFound(facultyName)
        if faculty:
            departmentName = input("Enter Department Name: ")
            department = faculty.departmentFound(departmentName)
            if department:
                yearName = input("Enter Current Year Name: ")
                year = department.yearFound(yearName)
                if year:
                    year.sendStudentToNextYear(department)
                else:
                    print("Year not found.")
            else:
                print("Department not found.")
        else:
            print("Faculty not found.")
        
    elif choice == '8':
        university.setUniversityDirector()
        
    elif choice == '9':
        facultyName = input("Enter Faculty Name: ")
        faculty = university.facultyFound(facultyName)
        if faculty:
            faculty.setFacultyDirector()
        else:
            print("Faculty not found.")
        
    elif choice == '10':
        facultyName = input("Enter Faculty Name: ")
        faculty = university.facultyFound(facultyName)
        if faculty:
            departmentName = input("Enter Department Name: ")
            department = faculty.departmentFound(departmentName)
            if department:
                department.setDepartmentChief()
            else:
                print("Department not found.")
        else:
            print("Faculty not found.")
        
    elif choice == '11':
        facultyName = input("Enter Faculty Name: ")
        faculty = university.facultyFound(facultyName)
        if faculty:
            departmentName = input("Enter Department Name: ")
            department = faculty.departmentFound(departmentName)
            if department:
                yearName = input("Enter Year Name: ")
                year = department.yearFound(yearName)
                if year:
                    if department.chief:
                        department.chief.calculateMarks(year)
                    else:
                        print("Department Chief not set.")
                else:
                    print("Year not found.")
            else:
                print("Department not found.")
        else:
            print("Faculty not found.")
        
    elif choice == '12':
        print("Exiting...")
        break
        
    else:
        print("Invalid choice. Please try again.")