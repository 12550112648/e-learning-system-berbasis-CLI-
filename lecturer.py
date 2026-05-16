from users.user import User
from contents.material import Material
from contents.assignment import Assignment


class Lecturer(User):
    def __init__(self, username):
        super().__init__(username, "Dosen")

    def upload_material(self, materials_list):
        title = input("Judul materi: ")
        description = input("Deskripsi materi: ")
        upload_date = input("Tanggal upload: ")
        file_type = input("Jenis file: ")

        material = Material(title, description, upload_date, file_type)
        materials_list.append(material)

        print("Materi berhasil diupload")

    def upload_assignment(self, assignments_list):
        title = input("Judul tugas: ")
        description = input("Deskripsi tugas: ")
        upload_date = input("Tanggal upload: ")
        deadline = input("Deadline tugas: ")
        # BUG FIX: max_score harus dikonversi ke int, bukan dibiarkan sebagai str
        max_score = int(input("Nilai maksimum: "))

        assignment = Assignment(
            title,
            description,
            upload_date,
            deadline,
            max_score
        )

        assignments_list.append(assignment)

        print("Tugas berhasil diupload")

    def view_submissions(self, submissions_list):
        print("\n=== DAFTAR SUBMISSION ===")

        if len(submissions_list) == 0:
            print("Belum ada submission")
            return

        for submission in submissions_list:
            submission.display_submission()
