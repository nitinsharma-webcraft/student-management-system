import database


def get_int_input(prompt):
  """User se sirf valid integer number lene ke liye helper function."""
  while True:
    try:
      return int(input(prompt))
    except ValueError:
      print("Error: Kripya sirf number enter karein.")


def print_table(students):
  """Students ke data ko clean table format mein dikhata hai."""
  print("\n" + "-" * 72)
  print(f"{'Roll No':<10} | {'Name':<20} | {'Course':<12} | {'Sem':<5} | {'Phone':<15}")
  print("-" * 72)
  for s in students:
    print(f"{s[0]:<10} | {s[1]:<20} | {s[2]:<12} | {s[3]:<5} | {s[4]:<15}")
  print("-" * 72)


def menu():
  database.connect_db()  # Start hote hi database aur table ready ho jayegi

  while True:
    print("\n===== Student Management System =====")
    print("1. Add New Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Apni choice enter karein (1-6): ").strip()

    if choice == "1":
      print("\n--- Add New Student ---")
      roll_no = get_int_input("Roll No: ")
      name = input("Name: ").strip()
      course = input("Course (e.g. BCA): ").strip()
      semester = get_int_input("Semester: ")
      phone = input("Phone Number: ").strip()

      if not name or not course or not phone:
        print("Error: Koi bhi field khaali nahi chhod sakte.")
      elif database.add_student(roll_no, name, course, semester, phone):
        print("Student successfully add ho gaya!")
      else:
        print("Error: Ye Roll No pehle se registered hai.")

    elif choice == "2":
      students = database.view_students()
      if not students:
        print("\nAbhi koi student record nahi mila.")
      else:
        print_table(students)

    elif choice == "3":
      print("\n--- Search Student ---")
      roll_no = get_int_input("Search karne ke liye Roll No enter karein: ")
      student = database.search_student(roll_no)
      if student:
        print_table([student])
      else:
        print("Is Roll No ka koi student nahi mila.")

    elif choice == "4":
      print("\n--- Update Student ---")
      roll_no = get_int_input("Update karne ke liye Roll No enter karein: ")
      existing = database.search_student(roll_no)
      if existing:
        print(f"Current Record -> Name: {existing[1]}, Course: {existing[2]}, Sem: {existing[3]}, Phone: {existing[4]}")
        name = input("Naya Name: ").strip()
        course = input("Naya Course: ").strip()
        semester = get_int_input("Naya Semester: ")
        phone = input("Naya Phone Number: ").strip()

        if not name or not course or not phone:
          print("Error: Koi bhi field khaali nahi chhod sakte.")
        elif database.update_student(roll_no, name, course, semester, phone):
          print("Record successfully update ho gaya!")
      else:
        print("Ye Roll No exist nahi karta.")

    elif choice == "5":
      print("\n--- Delete Student ---")
      roll_no = get_int_input("Delete karne ke liye Roll No enter karein: ")
      if database.delete_student(roll_no):
        print("Student record delete ho gaya.")
      else:
        print("Is Roll No ka koi student nahi mila.")

    elif choice == "6":
      print("Project close ho raha hai. Bye!")
      break

    else:
      print("Galat choice hai, 1 se 6 ke beech enter karein.")


if __name__ == "__main__":
  menu()