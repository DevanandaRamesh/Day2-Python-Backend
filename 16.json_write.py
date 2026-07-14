import json

student = {
    "name": "Devananda",
    "age": 22,
    "course": "MCA"
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("JSON File Created Successfully")