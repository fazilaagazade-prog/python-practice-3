class Student:
    count = 0

    def __init__(self, name, group):
        self.name = name
        self.group = group
        self.grades = []
        Student.count += 1

    def add_grade(self, score):
        if score < 0 or score > 100:
            raise ValueError("Bal 0-100 arasında olmalıdır")
        self.grades.append(score)

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def letter(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

    def report(self):
        return f"{self.name} ({self.group}): orta {round(self.average(), 1)}, qiymət {self.letter()}"


s1 = Student("Fazile", "P-102")
s1.add_grade(90)
s1.add_grade(87)
print(s1.report())

s2 = Student("Sefiqe", "P-102")
print(s2.report())

try:
    s2.add_grade(150)
except ValueError as ex:
    print(ex)

print(Student.count)
