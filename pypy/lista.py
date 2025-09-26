scores = [10, 30, 50, 40, 60]

students = ["Mark","Amber","Sandy","Anita"]

print (len(scores))
print (scores[len(scores)-1])

print(students[0])
print(students[len(students)-1])
print(students[-1])

for score in scores:
    print(score, end=' ')

for student in students:
    print(student, end=' ')

has_mark = "Mark" in students

print("Van-e Mark nevű tanulónk??")
if(has_mark):
    print("Igen van Réka tanulónk!")
else:
    print("Nincs Réka tanulónk!")

students.append("Réka")

has_reka = "Réka" in students

print("Van-e Réka nevű tanulónk?")
if(has_reka):
    print("Igen van Réka nevű tanulónk!")
else:
    print("Nincs Réka nevű tanulónk")


student_name = "Arnold"

if student_name in students:
    print(f"{student_name} már benne van a tanulók listájában.")

else:
    student.append(student_name)
    print(f"{student_name} hozzá lett adva a tanulók listájához.")
          
for student in students:
    print(f"\t -{student}")