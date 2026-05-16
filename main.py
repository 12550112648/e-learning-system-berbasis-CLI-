from users.lecturer import Lecturer
from users.student import Student


materials_list = []
assignments_list = []
submissions_list = []


while True:
    print("\n=== E-LEARNING SYSTEM ===")
    print("1. Login sebagai Dosen")
    print("2. Login sebagai Mahasiswa")
    print("3. Keluar")

    login_choice = input("Pilih menu: ")

    # LOGIN DOSEN
    if login_choice == "1":
        username = input("Masukkan nama dosen: ")

        lecturer = Lecturer(username)
        lecturer.login()

        while True:
            print("\n=== MENU DOSEN ===")
            print("1. Upload Materi")
            print("2. Upload Tugas")
            print("3. Lihat Submission")
            print("4. Logout")

            choice = input("Pilih menu: ")

            if choice == "1":
                lecturer.upload_material(materials_list)

            elif choice == "2":
                lecturer.upload_assignment(assignments_list)

            elif choice == "3":
                lecturer.view_submissions(submissions_list)

            elif choice == "4":
                print("Logout berhasil")
                break

            else:
                print("Menu tidak tersedia")

    # LOGIN MAHASISWA
    elif login_choice == "2":
        username = input("Masukkan nama mahasiswa: ")

        student = Student(username)
        student.login()

        while True:
            print("\n=== MENU MAHASISWA ===")
            print("1. Lihat Materi")
            print("2. Lihat Tugas")
            print("3. Submit Tugas")
            print("4. Logout")

            choice = input("Pilih menu: ")

            if choice == "1":
                student.view_materials(materials_list)

            elif choice == "2":
                student.view_assignments(assignments_list)

            elif choice == "3":
                student.submit_assignment(
                    assignments_list,
                    submissions_list
                )

            elif choice == "4":
                print("Logout berhasil")
                break

            else:
                print("Menu tidak tersedia")

    elif login_choice == "3":
        print("Program selesai")
        break

    else:
        print("Pilihan tidak valid")
