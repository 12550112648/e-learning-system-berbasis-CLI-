from contents.learning_content import LearningContent


class Assignment(LearningContent):
    def __init__(
        self,
        title,
        description,
        upload_date,
        deadline,
        max_score
    ):
        super().__init__(title, description, upload_date)

        self.deadline = deadline
        # BUG FIX: pastikan max_score tersimpan sebagai int
        # untuk mendukung perbandingan numerik (misal: score > max_score)
        self.max_score = int(max_score)

    def display_info(self):
        print("\n=== TUGAS ===")
        super().display_info()
        print(f"Deadline: {self.deadline}")
        print(f"Nilai Maksimum: {self.max_score}")
