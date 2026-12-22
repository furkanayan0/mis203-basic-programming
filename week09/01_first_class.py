class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = stuent_id
ali = Student("Ali Yilmaz", "2606452100")
ayse = Student("Ayse Demir", "264562130")
print(ali.name, ali.student_id)
print(ayse.name, ayse.student_id)
ali.name = "Ali Can Yilmaz"
print(ali.name)
print(type(ali))