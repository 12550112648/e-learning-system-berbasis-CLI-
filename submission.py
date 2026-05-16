class Submission:
    def __init__(self, student_name, assignment_title, submit_date):
        self.student_name = student_name
        self.assignment_title = assignment_title
        self.submit_date = submit_date

    def display_submission(self):
        print(f"Mahasiswa: {self.student_name}")
        print(f"Tugas: {self.assignment_title}")
        print(f"Tanggal Submit: {self.submit_date}")
        print("-" * 30)
