import csv
import os
import re

FILE_NAME = "students.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Student_ID",
            "Name",
            "Age",
            "Gender",
            "Department",
            "Year",
            "Email",
            "Phone",
            "CGPA"
        ])
# ---------------- EMAIL VALIDATION ---------------- #

def validate_email(email):

    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

    if re.match(pattern, email):
        return True

    return False
# ---------------- PHONE VALIDATION ---------------- #
def validate_phone(phone):

    if len(phone) == 10 and phone.isdigit():
        return True

    return False
# ---------------- CGPA VALIDATION ---------------- #

def validate_cgpa(cgpa):

    try:
        cgpa = float(cgpa)

        if 0 <= cgpa <= 10:
            return True

        return False

    except ValueError:
        return False



# ---------------- ADD STUDENT ---------------- #
def add_student():

    student_id = input("Enter Student ID: ").strip()

    # Check duplicate ID
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row and row[0].strip() == student_id:
                print("\n❌ Student ID already exists!")
                return


    name = input("Enter Name: ")


    # Age Validation
    while True:

        age = input("Enter Age: ").strip()

        if validate_age(age):
            break

        print("❌ Invalid Age! Please enter age between 15 and 100.")


    gender = input("Enter Gender: ")
    department = input("Enter Department: ")
    year = input("Enter Year: ")


    # Email Validation
    while True:

        email = input("Enter Email: ").strip()

        if validate_email(email):
            break

        print("❌ Invalid Email! Please enter a valid email.")


    # Phone Number Validation
    while True:

        phone = input("Enter Phone Number: ").strip()

        if validate_phone(phone):
            break

        print("❌ Invalid Phone Number! Please enter exactly 10 digits.")


    # CGPA Validation
    while True:

        cgpa = input("Enter CGPA: ").strip()

        if validate_cgpa(cgpa):
            break

        print("❌ Invalid CGPA! Please enter a value between 0 and 10.")


    # Store Data in CSV
    with open(FILE_NAME, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            student_id,
            name,
            age,
            gender,
            department,
            year,
            email,
            phone,
            cgpa
        ])


    print("\n✅ Student Added Successfully!\n")
# ---------------- VIEW STUDENTS ---------------- #

def view_students():

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        header = next(reader)

        print("\n" + "=" * 120)
        print(
            f"{'ID':<8}"
            f"{'Name':<25}"
            f"{'Age':<8}"
            f"{'Gender':<10}"
            f"{'Department':<15}"
            f"{'Year':<12}"
            f"{'Email':<30}"
            f"{'Phone':<12}"
            f"{'CGPA':<8}"
        )

        print("=" * 120)


        found = False

        for row in reader:

            if row:

                found = True

                print(
                    f"{row[0]:<8}"
                    f"{row[1]:<25}"
                    f"{row[2]:<8}"
                    f"{row[3]:<10}"
                    f"{row[4]:<15}"
                    f"{row[5]:<12}"
                    f"{row[6]:<30}"
                    f"{row[7]:<12}"
                    f"{row[8]:<8}"
                )


        print("=" * 120)


        if not found:
            print("\n❌ No Students Found!")

# ---------------- SEARCH STUDENT ---------------- #

def search_student():

    search_id = input("Enter Student ID to Search: ").strip()

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        next(reader)

        found = False

        for row in reader:

            if not row:
                continue

            if row[0].strip() == search_id:

                print("\nStudent Found")
                print("-" * 40)
                print(f"Student ID : {row[0]}")
                print(f"Name       : {row[1]}")
                print(f"Age        : {row[2]}")
                print(f"Gender     : {row[3]}")
                print(f"Department : {row[4]}")
                print(f"Year       : {row[5]}")
                print(f"Email      : {row[6]}")
                print(f"Phone      : {row[7]}")
                print(f"CGPA       : {row[8]}")
                print("-" * 40)

                found = True
                break

        if not found:
            print("\n❌ Student Not Found!")


# ---------------- UPDATE STUDENT ---------------- #

def update_student():

    update_id = input("Enter Student ID to Update: ").strip()

    students = []
    found = False

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        header = next(reader)

        for row in reader:

            if not row:
                continue

            if row[0].strip() == update_id:

                print("\n✅ Student Found!\n")


                row[1] = input("Enter New Name: ")


                # Age Validation
                while True:

                    age = input("Enter New Age: ").strip()

                    if validate_age(age):
                        row[2] = age
                        break

                    print("❌ Invalid Age! Please enter age between 15 and 100.")


                row[3] = input("Enter New Gender: ")
                row[4] = input("Enter New Department: ")
                row[5] = input("Enter New Year: ")


                # Email Validation
                while True:

                    email = input("Enter New Email: ").strip()

                    if validate_email(email):
                        row[6] = email
                        break

                    print("❌ Invalid Email! Please enter a valid email.")


                # Phone Number Validation
                while True:

                    phone = input("Enter New Phone Number: ").strip()

                    if validate_phone(phone):
                        row[7] = phone
                        break

                    print("❌ Invalid Phone Number! Please enter exactly 10 digits.")


                # CGPA Validation
                while True:

                    cgpa = input("Enter New CGPA: ").strip()

                    if validate_cgpa(cgpa):
                        row[8] = cgpa
                        break

                    print("❌ Invalid CGPA! Please enter a value between 0 and 10.")


                found = True


            students.append(row)


    if found:

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(header)
            writer.writerows(students)

        print("\n✅ Student Updated Successfully!")

    else:

        print("\n❌ Student ID Not Found!")
# ---------------- DELETE STUDENT ---------------- #

def delete_student():

    delete_id = input("Enter Student ID to Delete: ").strip()

    students = []
    found = False

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        header = next(reader)

        for row in reader:

            if not row:
                continue

            if row[0].strip() == delete_id:

                found = True

                print("\nStudent Found:")
                print("-" * 40)
                print(f"Student ID : {row[0]}")
                print(f"Name       : {row[1]}")
                print(f"Department : {row[4]}")
                print(f"CGPA       : {row[8]}")
                print("-" * 40)

                choice = input("Are you sure you want to delete? (yes/no): ").lower()

                if choice == "yes":

                    continue   # Delete this student

                else:

                    students.append(row)
                    print("\n❌ Delete Cancelled!")

                    continue


            students.append(row)


    if found:

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(header)
            writer.writerows(students)

        if choice == "yes":
            print("\n✅ Student Deleted Successfully!")

    else:

        print("\n❌ Student ID Not Found!")
# ---------------- SHOW TOPPER ---------------- #

def show_topper():

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        next(reader)

        topper = None

        for row in reader:

            if not row:
                continue

            if topper is None:
                topper = row

            elif float(row[8]) > float(topper[8]):
                topper = row

    if topper:

        print("\n" + "=" * 40)
        print("🏆 TOPPER DETAILS")
        print("=" * 40)
        print(f"Student ID : {topper[0]}")
        print(f"Name       : {topper[1]}")
        print(f"Age        : {topper[2]}")
        print(f"Gender     : {topper[3]}")
        print(f"Department : {topper[4]}")
        print(f"Year       : {topper[5]}")
        print(f"Email      : {topper[6]}")
        print(f"Phone      : {topper[7]}")
        print(f"CGPA       : {topper[8]}")
        print("=" * 40)

    else:
        print("\nNo student records found!")
# ---------------- TOTAL STUDENTS ---------------- #

def total_students():

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        next(reader)

        count = 0

        for row in reader:

            if row:
                count += 1

    print(f"\n📊 Total Students = {count}")
# ---------------- SEARCH STUDENT BY NAME ---------------- #

def search_student_by_name():

    search_name = input("Enter Student Name: ").strip().lower()

    found = False

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            if not row:
                continue

            if search_name in row[1].lower():

                print("\n" + "=" * 40)
                print("STUDENT FOUND")
                print("=" * 40)
                print(f"Student ID : {row[0]}")
                print(f"Name       : {row[1]}")
                print(f"Age        : {row[2]}")
                print(f"Gender     : {row[3]}")
                print(f"Department : {row[4]}")
                print(f"Year       : {row[5]}")
                print(f"Email      : {row[6]}")
                print(f"Phone      : {row[7]}")
                print(f"CGPA       : {row[8]}")
                print("=" * 40)

                found = True

        if not found:
            print("\n❌ Student Not Found!")