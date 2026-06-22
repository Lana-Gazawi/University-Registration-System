# By: Lana Jehad Gazawi - 3230601010

students = {}
courses = {}

DATA_FILE = "university_data.txt"


# ── LOAD & SAVE ──────────────────────────────────────────────────────────────

def load_data():
    global students, courses
    try:
        with open(DATA_FILE, "r") as f:
            lines = f.read().splitlines()
    except FileNotFoundError:
        print("No saved data found.")
        return

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        if line == "[STUDENT]":
            sid      = lines[i+1].replace("ID:", "").strip()
            name     = lines[i+2].replace("Name:", "").strip()
            c_str    = lines[i+3].replace("Courses:", "").strip()
            enrolled = set(c_str.split(", ")) if c_str else set()
            students[sid] = {"name": name, "courses": enrolled}
            i += 4

        elif line == "[COURSE]":
            code     = lines[i+1].replace("Code:", "").strip()
            name     = lines[i+2].replace("Name:", "").strip()
            capacity = int(lines[i+3].replace("Capacity:", "").strip())
            s_str    = lines[i+4].replace("Students:", "").strip()
            enrolled = s_str.split(", ") if s_str else []
            courses[code] = {"name": name, "capacity": capacity, "students": enrolled}
            i += 5

        else:
            i += 1

    print("Data loaded successfully!")


def save_data():
    with open(DATA_FILE, "w") as f:
        for sid, info in students.items():
            course_str = ", ".join(info["courses"]) if info["courses"] else ""
            f.write("[STUDENT]\n")
            f.write(f"ID: {sid}\n")
            f.write(f"Name: {info['name']}\n")
            f.write(f"Courses: {course_str}\n")
            f.write("\n")

        for code, info in courses.items():
            student_str = ", ".join(info["students"]) if info["students"] else ""
            f.write("[COURSE]\n")
            f.write(f"Code: {code}\n")
            f.write(f"Name: {info['name']}\n")
            f.write(f"Capacity: {info['capacity']}\n")
            f.write(f"Students: {student_str}\n")
            f.write("\n")

    print("Data saved successfully!")


# ── ADD STUDENT ───────────────────────────────────────────────────────────────
# Only asks for ID and name. Enrollment happens through (option 3).

def add_student():
    print("\nAdding a Student")
    print("-" * 50)

    ID = input("Enter Student ID (e.g. 'S001'): ").strip().upper()
    if not ID:
        print("Error: Student ID cannot be empty.")
        return
    if ID in students:
        print(f"Error: Student ID '{ID}' already exists.")
        return
    
    fname = input("Enter First Name: ").strip()
    if not fname.replace(" ", "").isalpha():
        print("Error: First name must contain letters only.")
        return

    lname = input("Enter Last Name: ").strip()
    if not lname.replace(" ", "").isalpha():
        print("Error: Last name must contain letters only.")
        return

    students[ID] = {"name": fname + " " + lname, "courses": set()}
    print(f"\nStudent '{fname} {lname}' added successfully!")
    print("You can now register them in courses using option 3.")


# ── ADD COURSE ────────────────────────────────────────────────────────────────
# Only asks for code, name, and capacity. Enrollment happens through (option 3).

def add_course():
    print("\nAdding a Course")
    print("-" * 50)

    code = input("Enter Course Code (e.g. 'CS101'): ").strip().upper()
    if not code:
        print("Error: Course code cannot be empty.")
        return
    if code in courses:
        print(f"Error: Course '{code}' already exists.")
        return

    name = input("Enter Course Name: ").strip()
    if not name:
        print("Error: Course name cannot be empty.")
        return
    if not name.replace(" ", "").isalpha():
        print("Error: Course name must contain letters only.")
        return

    try:
        capacity = int(input("Enter Course Capacity: "))
        if capacity <= 0:
            print("Error: Capacity must be greater than zero.")
            return
    except ValueError:
        print("Error: Please enter a number.")
        return

    courses[code] = {"name": name, "capacity": capacity, "students": []}
    print(f"\nCourse '{name}' ({code}) added successfully!")
    print("You can now register students using option 3.")


# ── REGISTER COURSE ───────────────────────────────────────────────────────────
# Shows a list of available students and courses.

def register_course():
    # Show all students so user can pick
    if not students:
        print("No students in the system. Please add a student first.")
        return
    if not courses:
        print("No courses in the system. Please add a course first.")
        return

    print("\nAvailable Students:")
    print("-" * 40)
    for sid, info in students.items():
        print(f"  {sid} - {info['name']}")

    student_id = input("\nEnter Student ID: ").strip().upper()
    if student_id not in students:
        print("Error: Student ID not found.")
        return

    # Show all courses with their names and available spots
    print("\nAvailable Courses:")
    print("-" * 40)
    for code, info in courses.items():
        spots_left = info["capacity"] - len(info["students"])
        enrolled   = "FULL" if spots_left == 0 else f"{spots_left} spots left"
        print(f"  {code} - {info['name']} ({enrolled})")

    course_code = input("\nEnter Course Code: ").strip().upper()
    if course_code not in courses:
        print("Error: Course code not found.")
        return
    if student_id in courses[course_code]["students"]:
        print("Error: Student is already registered in this course.")
        return
    if len(courses[course_code]["students"]) >= courses[course_code]["capacity"]:
        print("Error: Course is full.")
        return

    students[student_id]["courses"].add(course_code)
    courses[course_code]["students"].append(student_id)
    print(f"\nSuccess! {students[student_id]['name']} registered in {courses[course_code]['name']}.")


# ── DROP COURSE ───────────────────────────────────────────────────────────────
# Shows the student's current courses so user can pick which one to drop.

def drop_course():
    if not students:
        print("No students in the system.")
        return

    print("\nAvailable Students:")
    print("-" * 40)
    for sid, info in students.items():
        print(f"  {sid} - {info['name']}")

    student_id = input("\nEnter Student ID: ").strip().upper()
    if student_id not in students:
        print("Error: Student ID not found.")
        return

    enrolled = students[student_id]["courses"]
    if not enrolled:
        print(f"{students[student_id]['name']} is not enrolled in any courses.")
        return

    print(f"\nCourses {students[student_id]['name']} is enrolled in:")
    print("-" * 40)
    for c in enrolled:
        course_name = courses[c]["name"] if c in courses else "Unknown"
        print(f"  {c} - {course_name}")

    course_code = input("\nEnter Course Code to drop: ").strip().upper()
    if course_code not in courses:
        print("Error: Course code not found.")
        return
    if student_id not in courses[course_code]["students"]:
        print("Error: Student is not enrolled in this course.")
        return

    students[student_id]["courses"].remove(course_code)
    courses[course_code]["students"].remove(student_id)
    print(f"\nSuccess! {students[student_id]['name']} dropped from {courses[course_code]['name']}.")


# ── VIEW FUNCTIONS ────────────────────────────────────────────────────────────

def view_courses_by_student():
    if not students:
        print("No students in the system.")
        return

    print("\nAvailable Students:")
    print("-" * 40)
    for sid, info in students.items():
        print(f"  {sid} - {info['name']}")

    student_id = input("\nEnter Student ID: ").strip().upper()
    if student_id not in students:
        print("Error: Student not found.")
        return

    name     = students[student_id]["name"]
    enrolled = students[student_id]["courses"]
    print(f"\nCourses for {name} ({student_id}):")
    print("-" * 40)
    if enrolled:
        for c in enrolled:
            course_name = courses[c]["name"] if c in courses else "Unknown"
            print(f"  {c} - {course_name}")
    else:
        print("  Not enrolled in any courses.")


def view_students_by_course():
    if not courses:
        print("No courses in the system.")
        return

    print("\nAvailable Courses:")
    print("-" * 40)
    for code, info in courses.items():
        print(f"  {code} - {info['name']}")

    course_code = input("\nEnter Course Code: ").strip().upper()
    if course_code not in courses:
        print("Error: Course not found.")
        return

    name     = courses[course_code]["name"]
    enrolled = courses[course_code]["students"]
    print(f"\nStudents in {name} ({course_code}):")
    print("-" * 40)
    if enrolled:
        for s in enrolled:
            student_name = students[s]["name"] if s in students else "Unknown"
            print(f"  {s} - {student_name}")
    else:
        print("  No students enrolled.")


def display_all_students():
    if not students:
        print("No students in the system.")
        return
    print("\n" + "=" * 50)
    print(" " * 15 + "ALL STUDENTS")
    print("=" * 50)
    for ID, info in students.items():
        print(f"  ID     : {ID}")
        print(f"  Name   : {info['name']}")
        if info["courses"]:
            for c in info["courses"]:
                course_name = courses[c]["name"] if c in courses else "Unknown"
                print(f"           {c} - {course_name}")
        else:
            print(f"  Courses: None")
        print("-" * 50)


def display_all_courses():
    if not courses:
        print("No courses in the system.")
        return
    print("\n" + "=" * 50)
    print(" " * 15 + "ALL COURSES")
    print("=" * 50)
    for code, info in courses.items():
        print(f"  Code    : {code}")
        print(f"  Name    : {info['name']}")
        print(f"  Enrolled: {len(info['students'])}/{info['capacity']}")
        print("-" * 50)


# ── STARTUP & MAIN MENU ───────────────────────────────────────────────────────

print("=" * 50)
print(" " * 10 + "COURSE REGISTRATION SYSTEM")
print("=" * 50)
load_data()

while True:
    print("\n" + "=" * 50)
    print("MAIN MENU")
    print("=" * 50)
    print("  1. Add Student")
    print("  2. Add Course")
    print("  3. Register Student in a Course")
    print("  4. Drop Student from a Course")
    print("  5. View Courses by Student")
    print("  6. View Students by Course")
    print("  7. Display All Students")
    print("  8. Display All Courses")
    print("  9. Exit")
    print("10")
    print("=" * 50)

    try:
        menu = int(input("Choose an option (1-9): "))
    except ValueError:
        print("Invalid input! Please enter a number between 1 and 9.")
        continue

    if menu == 1:
        while True:
            add_student()
            if input("\nAdd another student? (yes/no): ").strip().lower() != "yes":
                break

    elif menu == 2:
        while True:
            add_course()
            if input("\nAdd another course? (yes/no): ").strip().lower() != "yes":
                break

    elif menu == 3:
        while True:
            register_course()
            if input("\nRegister another? (yes/no): ").strip().lower() != "yes":
                break

    elif menu == 4:
        while True:
            drop_course()
            if input("\nDrop another? (yes/no): ").strip().lower() != "yes":
                break

    elif menu == 5:
        while True:
            view_courses_by_student()
            if input("\nView another student? (yes/no): ").strip().lower() != "yes":
                break

    elif menu == 6:
        while True:
            view_students_by_course()
            if input("\nView another course? (yes/no): ").strip().lower() != "yes":
                break

    elif menu == 7:
        display_all_students()

    elif menu == 8:
        display_all_courses()

    elif menu == 9:
        save_data()
        print("\n" + "=" * 50)
        print(" " * 10 + "Thank you for using the system!")
        print(" " * 20 + "Goodbye!")
        print("=" * 50)
        break
    elif menu == 10:
        print("lana jehad")
    else:
        print("Invalid choice! Please enter a number between 1 and 9.")
