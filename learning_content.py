class LearningContent:
    def __init__(self, title, description, upload_date):
        self.title = title
        self.description = description
        self.upload_date = upload_date

    def display_info(self):
        print(f"Judul: {self.title}")
        print(f"Deskripsi: {self.description}")
        print(f"Tanggal Upload: {self.upload_date}")
