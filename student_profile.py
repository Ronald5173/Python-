print("===== STUDENT PROFILE SYSTEM =====")

# Get user input
name = input("Enter full name: ")

age_input = input("Enter age: ")
age = int(age_input)

gpa_input = input("Enter GPA: ")
gpa = float(gpa_input)

courses_input = input("Enter courses (comma-separated): ")
courses = [course.strip() for course in courses_input.split(",")]

# Boolean values
deans_list = gpa >= 3.5
is_minor = age < 18

# Store data in dictionary
student_profile = {
    "name": name,
    "age": age,
    "gpa": gpa,
    "courses": courses,
    "num_courses": len(courses)
}

# Display type conversions
print("\n===== TYPE CONVERSION =====")
print(f"Age Input Type: {type(age_input).__name__}")
print(f"Age Converted Type: {type(age).__name__}")

print(f"GPA Input Type: {type(gpa_input).__name__}")
print(f"GPA Converted Type: {type(gpa).__name__}")

print(f"Courses Input Type: {type(courses_input).__name__}")
print(f"Courses Converted Type: {type(courses).__name__}")

# Display student profile
print("\n===== STUDENT PROFILE =====")
print(f"Name:        {student_profile['name']}")
print(f"Age:         {student_profile['age']} ({'Minor' if is_minor else 'Adult'})")
print(f"GPA:         {student_profile['gpa']:.2f}")
print(f"Courses:     {student_profile['courses']}")
print(f"# Courses:   {student_profile['num_courses']}")
print(f"Dean's List: {'Yes' if deans_list else 'No'}")
print("===========================")

# Demonstrate data types
print("\n===== DATA TYPES USED =====")
print(f"str   : {type(name).__name__}")
print(f"int   : {type(age).__name__}")
print(f"float : {type(gpa).__name__}")
print(f"bool  : {type(deans_list).__name__}")
print(f"list  : {type(courses).__name__}")
print(f"dict  : {type(student_profile).__name__}")
