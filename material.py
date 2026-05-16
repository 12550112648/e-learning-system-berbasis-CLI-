from contents.learning_content import LearningContent


class Material(LearningContent):
    def __init__(self, title, description, upload_date, file_type):
        super().__init__(title, description, upload_date)
        self.file_type = file_type

    def display_info(self):
        print("\n=== MATERI ===")
        super().display_info()
        print(f"Jenis File: {self.file_type}")
