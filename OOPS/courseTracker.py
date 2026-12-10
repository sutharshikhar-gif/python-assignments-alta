class CourseStudent:
    def __init__(self, course_name, student_name, roll_number,assignment_marks,quiz_marks,practical_marks):
        self.course_name = course_name
        self.student_name = student_name
        self.roll_number = roll_number
        self.assignment_marks = assignment_marks
        self.quiz_marks = quiz_marks
        self.practical_marks = practical_marks

    def results(self):
        total_marks = self.assignment_marks + self.quiz_marks + self.practical_marks
        percentage = (total_marks / 300) * 100
        p= round(percentage, 2)
        if(p>=85):
            return "Excellent"
        elif(p>=70):
            return "Good"
        elif(p>=40):
            return "Needs Improvement"
        else:
            return "Fail"

    def display_info(self):
        print(f"Course Name: {self.course_name}")
        print(f"Student Name: {self.student_name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Assignment Marks: {self.assignment_marks}")
        print(f"Quiz Marks: {self.quiz_marks}")
        print(f"Practical Marks: {self.practical_marks}")
        print(f"Result: {self.results()}")  


s1 = CourseStudent("Python Programming", "Ram", 101, 80, 90, 70)
s1.display_info()

# object state:- current values of the attributes of an object at a given point in time.