# 10_8_25_HW.py
class Attendence:
    Teacher = "Mr brown"
    room = "Science block"
    Year = "Year 8"

    def __init__(self, name, age, birthday, status):
        self.name = name 
        self.age = age
        self.birthday = birthday
        self.status = status  

    def display_info(self):
        return f"Name: {self.name}, Age: {self.age}, Birthday: {self.birthday}, Status: {self.status}"

student_1 = Attendence("Aryan", 13, "2011-11-23", "Present")
student_2 = Attendence("Riya", 12, "2012-05-15", "Absent")


print("Attendance List:")
print(student_1.display_info())
print(student_2.display_info())
print(f"Teacher: {Attendence.Teacher}")
print(f"Room: {Attendence.room}")
print(f"Year: {Attendence.Year}")
print()



class Cube:
    def __init__(self, side_length):
        self.side_length = side_length

    def volume(self):
        return self.side_length ** 3

    def surface_area(self):
        return 6 * (self.side_length ** 2)


cube_1 = Cube(4)  
print("Cube Calculations:")
print(f"Side length: {cube_1.side_length}")
print(f"Volume: {cube_1.volume()}")
print(f"Surface Area: {cube_1.surface_area()}")
print()
