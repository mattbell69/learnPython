
contacts = {
    'number': 4,
    'students':
        [
            {'name':'matt bell','email':'mattbell@gmail.com'},
            {'name':'emma bell','email':'emmajlbell@gmail.com'},
            {'name':'ethan bell','email':'ethanmbell12@gmail.com'},
            {'name':'sophia bell','email':'sophia.erin.bell@gmail.com'}
        ]
}

print("Student emails")
for student in contacts["students"]:
    print(student["email"])
