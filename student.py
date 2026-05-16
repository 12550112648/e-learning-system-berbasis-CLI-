from users.user import User
from submissions.submission import Submission


class Student(User):
    def __init__(self, username):
        super().__init__(username, "Mahasiswa")

    def view_materials(self, materials_list):
        print("\n=== DAFTAR MATERI ===")

        if len(materials_list) == 0:
            print("Belum ada materi")
            return

        for material in materials_list:
            material.display_info()

    def view_assignments(self, assignments_list):
        print("\n=== DAFTAR TUGAS ===")

        if len(assignments_list) == 0:
            print("Belum ada tugas")
            return

        for assignment in assignments_list:
            assignment.display_info()

    def submit_assignment(self, assignments_list, submissions_list):
        # BUG FIX: Seluruh isi method tidak diindentasi (IndentationError)
        if len(assignments_list) == 0:
            print("Belum ada tugas")
            return

        print("\n=== PILIH TUGAS ===")

        for i, assignment in enumerate(assignments_list):
            print(f"{i + 1}. {assignment.title}")

        choice = int(input("Pilih nomor tugas: ")) - 1

        if 0 <= choice < len(assignments_list):

            selected_assignment = assignments_list[choice]

            # cek apakah mahasiswa sudah submit
            for submission in submissions_list:
                if (
                    submission.student_name == self.username
                    and submission.assignment_title == selected_assignment.title
                ):
                    print("Tugas sudah pernah dikumpulkan!")
                    return

            submit_date = input("Tanggal submit: ")

            new_submission = Submission(
                self.username,
                selected_assignment.title,
                submit_date
            )

            submissions_list.append(new_submission)

            print("Tugas berhasil dikumpulkan")

        else:
            print("Pilihan tidak valid")
