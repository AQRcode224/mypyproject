
def calculate_average(total, number_of_scores):
    return total / number_of_scores

def check_result(average):
    if average >= 50:
        return "pass"
    else:
        return "fail"

def calculate_grade(average):
    if average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"

name = input("student name: ")
name = name.strip()
if name == "":
    print("Student name cannot be empty")
    raise SystemExit
else:
    print("valid name")

try:
    age = int(input("student age: "))
except ValueError:
    print("Please enter a number")
    raise SystemExit

if age <= 0:
    print("Invalid age")
    raise SystemExit
else:
    print("Valid age")
course = input("student course: ")
course = course.strip()
if course =="":
    print("Course cannot be empty")
    raise SystemExit
else:
    print("valid course")

state = input("student state: ")
state = state.strip()
if state == "":
    print("State cannot be empty")
    raise SystemExit
else:
    print("valid State")

level = (input("student level: "))
level =level.strip()

if level =="":
    print("Level cannot be empty")
    raise SystemExit

try:
    level = int(level)
 
except ValueError:
    print("Please enter a number")
    raise SystemExit
if level <=0:
    print("Invalid level")
    raise SystemExit
else: 
    print("valid level")

try:
    python_scores = int(input("python scores: "))
    networking_scores =int(input("networking scores: "))
    math_scores = int(input("math scores: "))
except ValueError:
    print("Please enter whole-number scores")
    raise SystemExit

students = {
    "name":name,
    "age":age,
    "course":course,
    "state":state,
    "level":level

} 
scores ={ 
"python": python_scores,
"Networking":networking_scores,
"Math":math_scores
}
students["scores"] = scores 
total = 0
valid_scores = True
for subject, score in scores.items():
    if score < 0 or score > 100:
           valid_scores = False
           print(f"invalid score for {subject}:{score}")
    else:
     total+=score 
if valid_scores:
    print("All scores are valid")

    average = calculate_average(total, len(students["scores"]))
    students["average"] = average
    result = check_result(average)
    students["result"] = result

    grade = calculate_grade(average)
    students["grade"] = grade

    print("===== STUDENT RESULT =====")
    print("Name:", students["name"])
    print("Course:", students["course"])
    print("Level:", students["level"])
    print("Score:")

    for subject, score in scores.items():
        print(subject, score) 

    print("Total:", total)
    print(f"Average: {average:.2f}")
    print("Result:", students["result"])
    print("Grade:", students["grade"])
    print("Age:", students["age"])
    print("State:", students["state"])

else:
    print("Cannot generate student result. Please correct the invalid scores above.")











