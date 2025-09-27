class Student:
    def __init__(self, name, age, student_id,marks):
        self.name = name
        self.age = age
        self.student_id = student_id
        self.marks = marks

    def display_info(self):
        return f"Name: {self.name}, Age: {self.age}, Student ID: {self.student_id}"
    def average_marks(marks):
        return sum(marks) / len(marks) if marks else 0
    
Student1 = Student("Pankaj", 21, "MDS29", [85, 90, 78])
print(Student1.display_info())
print(f"Average Marks: {Student.average_marks(Student1.marks)}")