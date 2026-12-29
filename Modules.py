FILE 1:

def total_marks(m1, m2, m3):
  return m1 + m2 + m3


def average(total):
  return total / 3

def grade(avg):
  if avg >= 90:
    return "A"
  elif avg >= 75:
    return "B"
  elif avg >= 60:
    return "C"
  elif avg >= 50:
    return "D"
  else:
    return "Fail"

FILE 2:
import student

name = input("Enter Student Name: ")
m1 = int(input("Enter Mark 1: "))
m2 = int(input("Enter Mark 2: "))
m3 = int(input("Enter Mark 3: "))

total = student.total_marks(m1, m2, m3)
avg = student.average(total)
result = student.grade(avg)

print("\n--- Student Report ---")
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", avg)
print("Grade:", result)
