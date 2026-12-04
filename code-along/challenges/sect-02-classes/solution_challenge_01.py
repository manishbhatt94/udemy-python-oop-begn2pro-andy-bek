import datetime as dt
import random


def get_age(dob: dt.date, as_of: dt.date | None = None) -> int:
    """Calculate exact age in full years using only Python's standard library."""
    if as_of is None:
        as_of = dt.date.today()

    if dob > as_of:
        raise ValueError("Date of birth cannot be in the future.")

    return as_of.year - dob.year - (
            (as_of.month, as_of.day) < (dob.month, dob.day)
    )


spoorthy_date_of_birth = dt.date(2000, 3, 24)  # 24th March 2000.


class Student:
    educational_platform = "udemy"

    def __init__(self, name: str, age: int = get_age(spoorthy_date_of_birth)):
        self.name = name
        self.age = age

    def greet(self):
        prefix_choices = [
            "Hi, I'm",
            "Hey there, my name is",
            "Hi. Oh, my name is",
            "Namaskaara. Nanna hesaru",
        ]
        selected_prefix = random.choice(prefix_choices)
        return f"{selected_prefix} {self.name}"


if __name__ == '__main__':
    s1 = Student("Sagar M", 30)
    print(s1.greet())
    s2 = Student("Spoorthy Udayakumar Kulkarni")
    for _ in range(5):
        print(s2.greet())
    print(s2.age)
    student_names = [
        "Vidya Gowda",
        "Pragna Udayakumar Kulkarni",
        "B.S. Nishanth Athresh",
        "Shrihari Udayakumar Kulkarni",
        "Manish Bhatt",
        "Spoorthy Udayakumar Kulkarni",
    ]
    students = [Student(name) for name in student_names]
    for student in students:
        print(student.greet())
