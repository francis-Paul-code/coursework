import string
from typing import TypedDict
import random

# --------- GROUP MEMBERS -------------
# Francis Paul Musango - S25B23/019
# Edgar Baluku Mugisa - S25B23/040
# Joel Manzi- S25B23/062
# Maria Najjumba - S25B23/042
# Mugisha Amos Israel - S25B23/051
# -------------------------------------
class Student(TypedDict):
    id: int
    name: str
    score: float

class StudentData:
    students: list[Student]
    names_bank = [
        [
            "Francis", "Joseph", "Michael", "Daniel", "Peter", "John", "Paul", "Samuel",
            "David", "Robert", "James", "Andrew", "Benjamin", "Emmanuel", "Isaac",
            "Moses", "Stephen", "Thomas", "George", "Henry", "Charles", "Simon",
            "Matthew", "Anthony", "Nicholas", "Patrick", "Edward", "Ronald",
            "Victor", "Alex", "Martin", "Leonard", "Brian"
        ],
        [
            "Okello", "Kato", "Ssemakula", "Ochieng", "Mukasa", "Nsubuga", "Tumusiime",
            "Byaruhanga", "Kaggwa", "Namugongo", "Baluku", "Turyahabwe", "Bukenya",
            "Kasule", "Lukwago", "Mugisha", "Sserwadda", "Muwanga", "Kintu",
            "Atwine", "Nanyonjo", "Ssebagala", "Wasswa", "Kizito", "Kiyimba",
            "Katoogo", "Lwanga", "Ssekandi", "Nsereko", "Kawuma",
            "Rwabwogo", "Bbaale", "Kasaija"
        ]
    ]

    def __init__(self):
        self.students = self.generate_students()

    def insertion_sort(self, unsorted: list[Student]):
        arr = unsorted

        for i in range(1, len(arr)):
            current_index = i
            student = arr.pop(i)  # remove item at index i and return it
            n = i - 1
            while i >= 0:
                if (arr[i]['score'] > student['score']) or (arr[i]['id'] == student['id'] and arr[i]['id'] < student['id']):
                    current_index = n
                arr.insert(current_index, student)
                i -= 1

    def quick_sort(self, unsorted: list[Student]):  # Lomuto partitioning
        arr = unsorted
        pivot = unsorted[len(unsorted) - 1] # last value in array chosen as pivot
        i = -1
        for x in range(0, len(unsorted) - 1):
            if arr[x]['score'] < pivot['score'] or (arr[x]['score'] == pivot['score'] and arr[x]['id'] < pivot['id']): # score as primary differece or id used as tie breaker
                i += 1
                last_item = arr[i]
                arr[i] = arr[x]
                arr[x] = last_item



        next_item = arr[i + 1]
        last_item = arr[len(arr) - 1]

        arr[i + 1] = last_item
        arr[len(arr) - 1] = next_item

        return arr

    # Number 2

    # ascending sorted
    def generate_sorted_students(self):
        students = []  # array of empty students
        student_id = 1
        for x in self.names_bank[0]:  # O(n**2)
            for y in self.names_bank[1]:
                student = Student()  # init student object with empty values
                student['id'] = student_id
                student['score'] = random.randint(0, 100)
                student_id += 1
                student['name'] = f"{x} {y}"
                students.append(student)
        return students

    # decsending sort
    def generate_dec_sorted_students(self):
        students = []  # array of empty students
        student_id = 1055
        for x in self.names_bank[0]:  # O(n**2)
            for y in self.names_bank[1]:
                student = Student()  # init student object with empty values
                student['id'] = student_id
                student['score'] = random.randint(0, 100)
                student_id -= 1
                student['name'] = f"{x} {y}"
                students.append(student)

        return students

    # random sorting
    def generate_students(self):
        students = []  # array of empty students
        for x in self.names_bank[0]:  # O(n**2)
            for y in self.names_bank[1]:
                student = Student()  # init student object with empty values
                student['id'] = random.randint(0, 1055)
                student['score'] = random.randint(0, 100)
                student['name'] = f"{x} {y}"
                students.append(student)

        return students


students_data = StudentData()

random_sorted = students_data.generate_students()
asc_sorted = students_data.generate_sorted_students()
dec_sorted = students_data.generate_dec_sorted_students()

print(f"SORTED = {sorted}\nASC SORTED = {asc_sorted}\nDEC SORTED = {dec_sorted}")
# print(f"SORTED = {random_sorted}\n")
