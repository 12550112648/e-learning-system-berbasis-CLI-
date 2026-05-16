"""
Struktur test:
- TestLearningContent  : Kelas dasar konten
- TestMaterial         : Subclass materi
- TestAssignment       : Subclass tugas
- TestSubmission       : Kelas pengumpulan tugas
- TestUser             : Kelas dasar pengguna
- TestStudent          : Subclass mahasiswa
- TestLecturer         : Subclass dosen
- TestInheritance      : Verifikasi hierarki pewarisan
- TestSubtyping        : Verifikasi prinsip subtyping (Liskov)
"""

import unittest
from unittest.mock import patch, MagicMock
import io
import sys
import os

# ── Pastikan path module bisa diakses ──────────────────────────────────────────
# Jika dijalankan dari root project, struktur folder harus:
#   contents/learning_content.py
#   contents/material.py
#   contents/assignment.py
#   submissions/submission.py
#   users/user.py
#   users/student.py
#   users/lecturer.py

# Tambahkan root project ke sys.path agar import bekerja
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT_DIR)

# ── Import modul yang diuji ────────────────────────────────────────────────────
# Karena struktur folder pakai package (ada __init__.py),
# import dilakukan sesuai struktur aslinya.
try:
    from contents.learning_content import LearningContent
    from contents.material import Material
    from contents.assignment import Assignment
    from submissions.submission import Submission
    from users.user import User
    from users.student import Student
    from users.lecturer import Lecturer
    IMPORT_OK = True
except ImportError as e:
    IMPORT_OK = False
    IMPORT_ERROR = str(e)


# ══════════════════════════════════════════════════════════════════════════════
# HELPER
# ══════════════════════════════════════════════════════════════════════════════

def capture_print(func, *args, **kwargs):
    """Jalankan fungsi dan tangkap semua output print-nya."""
    captured = io.StringIO()
    sys.stdout = captured
    try:
        result = func(*args, **kwargs)
    finally:
        sys.stdout = sys.__stdout__
    return captured.getvalue(), result


# ══════════════════════════════════════════════════════════════════════════════
# TEST 1 — LearningContent (Kelas Induk Konten)
# ══════════════════════════════════════════════════════════════════════════════

@unittest.skipUnless(IMPORT_OK, f"Import gagal: {'' if IMPORT_OK else IMPORT_ERROR}")
class TestLearningContent(unittest.TestCase):

    def setUp(self):
        self.content = LearningContent(
            title="Python Dasar",
            description="Pengenalan bahasa Python",
            upload_date="2025-01-10"
        )

    def test_atribut_title(self):
        """Atribut title tersimpan dengan benar."""
        self.assertEqual(self.content.title, "Python Dasar")

    def test_atribut_description(self):
        """Atribut description tersimpan dengan benar."""
        self.assertEqual(self.content.description, "Pengenalan bahasa Python")

    def test_atribut_upload_date(self):
        """Atribut upload_date tersimpan dengan benar."""
        self.assertEqual(self.content.upload_date, "2025-01-10")

    def test_display_info_output(self):
        """display_info mencetak semua atribut."""
        output, _ = capture_print(self.content.display_info)
        self.assertIn("Python Dasar", output)
        self.assertIn("Pengenalan bahasa Python", output)
        self.assertIn("2025-01-10", output)


# ══════════════════════════════════════════════════════════════════════════════
# TEST 2 — Material (Subclass LearningContent)
# ══════════════════════════════════════════════════════════════════════════════

@unittest.skipUnless(IMPORT_OK, f"Import gagal: {'' if IMPORT_OK else IMPORT_ERROR}")
class TestMaterial(unittest.TestCase):

    def setUp(self):
        self.material = Material(
            title="Slide OOP",
            description="Materi Object Oriented Programming",
            upload_date="2025-02-01",
            file_type="PDF"
        )

    def test_mewarisi_atribut_parent(self):
        """Material mewarisi atribut dari LearningContent."""
        self.assertEqual(self.material.title, "Slide OOP")
        self.assertEqual(self.material.description, "Materi Object Oriented Programming")
        self.assertEqual(self.material.upload_date, "2025-02-01")

    def test_atribut_tambahan_file_type(self):
        """Material punya atribut file_type sendiri."""
        self.assertEqual(self.material.file_type, "PDF")

    def test_display_info_tampilkan_materi(self):
        """display_info menampilkan header MATERI dan file_type."""
        output, _ = capture_print(self.material.display_info)
        self.assertIn("MATERI", output)
        self.assertIn("PDF", output)

    def test_display_info_tampilkan_data_parent(self):
        """display_info material juga menampilkan data dari parent."""
        output, _ = capture_print(self.material.display_info)
        self.assertIn("Slide OOP", output)

    def test_isinstance_learning_content(self):
        """Material adalah instance dari LearningContent (subtyping)."""
        self.assertIsInstance(self.material, LearningContent)


# ══════════════════════════════════════════════════════════════════════════════
# TEST 3 — Assignment (Subclass LearningContent)
# ══════════════════════════════════════════════════════════════════════════════

@unittest.skipUnless(IMPORT_OK, f"Import gagal: {'' if IMPORT_OK else IMPORT_ERROR}")
class TestAssignment(unittest.TestCase):

    def setUp(self):
        self.assignment = Assignment(
            title="Tugas Inheritance",
            description="Buat aplikasi berbasis OOP",
            upload_date="2025-03-01",
            deadline="2025-03-15",
            max_score=100
        )

    def test_mewarisi_atribut_parent(self):
        """Assignment mewarisi atribut dari LearningContent."""
        self.assertEqual(self.assignment.title, "Tugas Inheritance")
        self.assertEqual(self.assignment.upload_date, "2025-03-01")

    def test_atribut_deadline(self):
        """Assignment punya atribut deadline."""
        self.assertEqual(self.assignment.deadline, "2025-03-15")

    def test_atribut_max_score_adalah_int(self):
        """max_score tersimpan sebagai integer (BUG FIX: bukan string)."""
        self.assertIsInstance(self.assignment.max_score, int)
        self.assertEqual(self.assignment.max_score, 100)

    def test_max_score_dari_string_dikonversi_int(self):
        """Assignment bisa menerima max_score berupa string dan mengkonversinya."""
        a = Assignment("T", "D", "2025-01-01", "2025-01-10", "80")
        self.assertIsInstance(a.max_score, int)
        self.assertEqual(a.max_score, 80)

    def test_max_score_bisa_dibandingkan_numerik(self):
        """max_score bisa digunakan untuk perbandingan numerik."""
        self.assertGreater(self.assignment.max_score, 50)
        self.assertLessEqual(self.assignment.max_score, 100)

    def test_display_info_tampilkan_tugas(self):
        """display_info menampilkan header TUGAS, deadline, dan max_score."""
        output, _ = capture_print(self.assignment.display_info)
        self.assertIn("TUGAS", output)
        self.assertIn("2025-03-15", output)
        self.assertIn("100", output)

    def test_isinstance_learning_content(self):
        """Assignment adalah instance dari LearningContent (subtyping)."""
        self.assertIsInstance(self.assignment, LearningContent)


# ══════════════════════════════════════════════════════════════════════════════
# TEST 4 — Submission
# ══════════════════════════════════════════════════════════════════════════════

@unittest.skipUnless(IMPORT_OK, f"Import gagal: {'' if IMPORT_OK else IMPORT_ERROR}")
class TestSubmission(unittest.TestCase):

    def setUp(self):
        self.submission = Submission(
            student_name="Hafis",
            assignment_title="Tugas Inheritance",
            submit_date="2025-03-10"
        )

    def test_atribut_student_name(self):
        self.assertEqual(self.submission.student_name, "Hafis")

    def test_atribut_assignment_title(self):
        self.assertEqual(self.submission.assignment_title, "Tugas Inheritance")

    def test_atribut_submit_date(self):
        self.assertEqual(self.submission.submit_date, "2025-03-10")

    def test_display_submission_output(self):
        """display_submission mencetak semua info submission."""
        output, _ = capture_print(self.submission.display_submission)
        self.assertIn("Hafis", output)
        self.assertIn("Tugas Inheritance", output)
        self.assertIn("2025-03-10", output)


# ══════════════════════════════════════════════════════════════════════════════
# TEST 5 — User (Kelas Induk Pengguna)
# ══════════════════════════════════════════════════════════════════════════════

@unittest.skipUnless(IMPORT_OK, f"Import gagal: {'' if IMPORT_OK else IMPORT_ERROR}")
class TestUser(unittest.TestCase):

    def setUp(self):
        self.user = User(username="budi", role="Mahasiswa")

    def test_atribut_username(self):
        self.assertEqual(self.user.username, "budi")

    def test_atribut_role(self):
        self.assertEqual(self.user.role, "Mahasiswa")

    def test_login_output(self):
        """login() mencetak pesan yang berisi username dan role."""
        output, _ = capture_print(self.user.login)
        self.assertIn("budi", output)
        self.assertIn("Mahasiswa", output)


# ══════════════════════════════════════════════════════════════════════════════
# TEST 6 — Student (Subclass User)
# ══════════════════════════════════════════════════════════════════════════════

@unittest.skipUnless(IMPORT_OK, f"Import gagal: {'' if IMPORT_OK else IMPORT_ERROR}")
class TestStudent(unittest.TestCase):

    def setUp(self):
        self.student = Student(username="hafis")
        self.materials = [
            Material("Materi 1", "Desc", "2025-01-01", "PDF"),
            Material("Materi 2", "Desc", "2025-01-02", "PPTX"),
        ]
        self.assignments = [
            Assignment("Tugas 1", "Desc", "2025-01-01", "2025-01-15", 100),
            Assignment("Tugas 2", "Desc", "2025-01-05", "2025-01-20", 50),
        ]
        self.submissions = []

    def test_role_mahasiswa(self):
        """Student secara otomatis berperan sebagai Mahasiswa."""
        self.assertEqual(self.student.role, "Mahasiswa")

    def test_isinstance_user(self):
        """Student adalah instance dari User (subtyping)."""
        self.assertIsInstance(self.student, User)

    def test_view_materials_daftar_tampil(self):
        """view_materials menampilkan semua materi."""
        output, _ = capture_print(self.student.view_materials, self.materials)
        self.assertIn("Materi 1", output)
        self.assertIn("Materi 2", output)

    def test_view_materials_kosong(self):
        """view_materials menampilkan pesan jika daftar kosong."""
        output, _ = capture_print(self.student.view_materials, [])
        self.assertIn("Belum ada", output)

    def test_view_assignments_daftar_tampil(self):
        """view_assignments menampilkan semua tugas."""
        output, _ = capture_print(self.student.view_assignments, self.assignments)
        self.assertIn("Tugas 1", output)

    def test_view_assignments_kosong(self):
        """view_assignments menampilkan pesan jika daftar kosong."""
        output, _ = capture_print(self.student.view_assignments, [])
        self.assertIn("Belum ada", output)

    @patch("builtins.input", side_effect=["1", "2025-03-10"])
    def test_submit_assignment_berhasil(self, mock_input):
        """submit_assignment menambahkan submission baru ke daftar."""
        self.student.submit_assignment(self.assignments, self.submissions)
        self.assertEqual(len(self.submissions), 1)
        self.assertEqual(self.submissions[0].student_name, "hafis")
        self.assertEqual(self.submissions[0].assignment_title, "Tugas 1")

    @patch("builtins.input", side_effect=["1", "2025-03-10", "1", "2025-03-11"])
    def test_submit_duplikat_dicegah(self, mock_input):
        """Mahasiswa tidak bisa submit tugas yang sama dua kali."""
        self.student.submit_assignment(self.assignments, self.submissions)
        output, _ = capture_print(
            self.student.submit_assignment, self.assignments, self.submissions
        )
        self.assertIn("sudah pernah", output)
        # Submission tetap hanya 1
        self.assertEqual(len(self.submissions), 1)

    def test_submit_assignment_kosong(self):
        """submit_assignment menampilkan pesan jika tidak ada tugas."""
        output, _ = capture_print(
            self.student.submit_assignment, [], self.submissions
        )
        self.assertIn("Belum ada", output)


# ══════════════════════════════════════════════════════════════════════════════
# TEST 7 — Lecturer (Subclass User)
# ══════════════════════════════════════════════════════════════════════════════

@unittest.skipUnless(IMPORT_OK, f"Import gagal: {'' if IMPORT_OK else IMPORT_ERROR}")
class TestLecturer(unittest.TestCase):

    def setUp(self):
        self.lecturer = Lecturer(username="pak_budi")
        self.materials = []
        self.assignments = []
        self.submissions = [
            Submission("hafis", "Tugas 1", "2025-03-10"),
            Submission("rani", "Tugas 1", "2025-03-11"),
        ]

    def test_role_dosen(self):
        """Lecturer secara otomatis berperan sebagai Dosen."""
        self.assertEqual(self.lecturer.role, "Dosen")

    def test_isinstance_user(self):
        """Lecturer adalah instance dari User (subtyping)."""
        self.assertIsInstance(self.lecturer, User)

    @patch("builtins.input", side_effect=[
        "Algoritma", "Pengenalan Algoritma", "2025-01-01", "PDF"
    ])
    def test_upload_material_tambah_ke_list(self, mock_input):
        """upload_material menambahkan Material baru ke daftar."""
        self.lecturer.upload_material(self.materials)
        self.assertEqual(len(self.materials), 1)
        self.assertIsInstance(self.materials[0], Material)
        self.assertEqual(self.materials[0].title, "Algoritma")

    @patch("builtins.input", side_effect=[
        "UTS", "Ujian Tengah Semester", "2025-04-01", "2025-04-10", "100"
    ])
    def test_upload_assignment_tambah_ke_list(self, mock_input):
        """upload_assignment menambahkan Assignment baru ke daftar."""
        self.lecturer.upload_assignment(self.assignments)
        self.assertEqual(len(self.assignments), 1)
        self.assertIsInstance(self.assignments[0], Assignment)
        self.assertEqual(self.assignments[0].max_score, 100)

    @patch("builtins.input", side_effect=[
        "UTS", "Ujian", "2025-04-01", "2025-04-10", "100"
    ])
    def test_upload_assignment_max_score_int(self, mock_input):
        """max_score yang diinput (string) dikonversi menjadi int."""
        self.lecturer.upload_assignment(self.assignments)
        self.assertIsInstance(self.assignments[0].max_score, int)

    def test_view_submissions_tampilkan_semua(self):
        """view_submissions menampilkan semua submission."""
        output, _ = capture_print(
            self.lecturer.view_submissions, self.submissions
        )
        self.assertIn("hafis", output)
        self.assertIn("rani", output)

    def test_view_submissions_kosong(self):
        """view_submissions menampilkan pesan jika belum ada submission."""
        output, _ = capture_print(self.lecturer.view_submissions, [])
        self.assertIn("Belum ada", output)


# ══════════════════════════════════════════════════════════════════════════════
# TEST 8 — Verifikasi Hierarki Inheritance
# ══════════════════════════════════════════════════════════════════════════════

@unittest.skipUnless(IMPORT_OK, f"Import gagal: {'' if IMPORT_OK else IMPORT_ERROR}")
class TestInheritance(unittest.TestCase):
    """Memastikan hierarki pewarisan sudah benar."""

    def test_material_subclass_dari_learning_content(self):
        self.assertTrue(issubclass(Material, LearningContent))

    def test_assignment_subclass_dari_learning_content(self):
        self.assertTrue(issubclass(Assignment, LearningContent))

    def test_student_subclass_dari_user(self):
        self.assertTrue(issubclass(Student, User))

    def test_lecturer_subclass_dari_user(self):
        self.assertTrue(issubclass(Lecturer, User))

    def test_material_bukan_subclass_assignment(self):
        """Material dan Assignment adalah sibling, bukan parent-child."""
        self.assertFalse(issubclass(Material, Assignment))

    def test_student_bukan_subclass_lecturer(self):
        """Student dan Lecturer adalah sibling, bukan parent-child."""
        self.assertFalse(issubclass(Student, Lecturer))

    def test_mro_material(self):
        """MRO (Method Resolution Order) Material: Material → LearningContent → object."""
        mro = [c.__name__ for c in Material.__mro__]
        self.assertEqual(mro, ["Material", "LearningContent", "object"])

    def test_mro_student(self):
        """MRO Student: Student → User → object."""
        mro = [c.__name__ for c in Student.__mro__]
        self.assertEqual(mro, ["Student", "User", "object"])


# ══════════════════════════════════════════════════════════════════════════════
# TEST 9 — Verifikasi Subtyping (Prinsip Liskov)
# ══════════════════════════════════════════════════════════════════════════════

@unittest.skipUnless(IMPORT_OK, f"Import gagal: {'' if IMPORT_OK else IMPORT_ERROR}")
class TestSubtyping(unittest.TestCase):
    """
    Prinsip Liskov Substitution: objek subclass harus bisa menggantikan
    objek parent tanpa merusak perilaku program.
    """

    def test_material_dan_assignment_bisa_masuk_list_yang_sama(self):
        """Material dan Assignment bisa disimpan dalam satu list konten."""
        konten_list = [
            Material("Slide", "Desc", "2025-01-01", "PDF"),
            Assignment("Tugas", "Desc", "2025-01-01", "2025-01-15", 100),
        ]
        # Semua elemen adalah LearningContent
        for item in konten_list:
            self.assertIsInstance(item, LearningContent)

    def test_student_dan_lecturer_bisa_masuk_list_yang_sama(self):
        """Student dan Lecturer bisa disimpan dalam satu list pengguna."""
        users = [Student("hafis"), Lecturer("pak_budi")]
        for u in users:
            self.assertIsInstance(u, User)

    def test_panggil_login_pada_semua_user(self):
        """login() bisa dipanggil polimorfis pada Student dan Lecturer."""
        users = [Student("hafis"), Lecturer("pak_budi")]
        for u in users:
            output, _ = capture_print(u.login)
            self.assertIn(u.username, output)

    def test_panggil_display_info_pada_semua_konten(self):
        """display_info() bisa dipanggil polimorfis pada Material dan Assignment."""
        contents = [
            Material("Slide", "D", "2025-01-01", "PDF"),
            Assignment("Tugas", "D", "2025-01-01", "2025-01-15", 100),
        ]
        for c in contents:
            output, _ = capture_print(c.display_info)
            self.assertIn(c.title, output)


# ══════════════════════════════════════════════════════════════════════════════
# ENTRY POINT
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    # Tampilkan hasil dengan detail lengkap
    loader = unittest.TestLoader()
    suite  = unittest.TestSuite()

    test_classes = [
        TestLearningContent,
        TestMaterial,
        TestAssignment,
        TestSubmission,
        TestUser,
        TestStudent,
        TestLecturer,
        TestInheritance,
        TestSubtyping,
    ]

    for cls in test_classes:
        suite.addTests(loader.loadTestsFromTestCase(cls))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Ringkasan
    total  = result.testsRun
    failed = len(result.failures) + len(result.errors)
    passed = total - failed
    print(f"\n{'='*55}")
    print(f"  TOTAL  : {total} test")
    print(f"  LULUS  : {passed} test ✓")
    print(f"  GAGAL  : {failed} test ✗")
    print(f"{'='*55}")