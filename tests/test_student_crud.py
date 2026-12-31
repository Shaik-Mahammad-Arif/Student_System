
from copy import deepcopy
import unittest

from students.student_crud import (
    add_student,
    search_student,
    delete_student,
    update_marks
)
from studentmanage import StudentManager
from unittest .mock import patch

class TestStudentCRUD(unittest.TestCase):

    def setUp(self):
        self.records = [
            {
                "Name": "Arif",
                "Roll_no": 101,
                "Section": "A",
                "Marks": 85
            }
        ]

    # ADD STUDENT
    def test_add_student(self):
        result = add_student(self.records.copy(), "Ali", 102, "B", 90)

        self.assertEqual(len(result), 2)

    def test_duplicate_roll_no(self):
        result = add_student(self.records.copy(), "Ali", 101, "B", 90)

        self.assertIsNone(result)
        self.assertEqual(len(self.records), 1)

    # SEARCH STUDENT
    def test_search_student(self):
        result = search_student(self.records, 101)

        self.assertEqual(result["Name"], "Arif")

    def test_search_student_not_found(self):
        result = search_student(self.records, 999)

        self.assertIsNone(result)

    # DELETE STUDENT
    def test_delete_student(self):
        result = delete_student(self.records.copy(), 101)

        self.assertEqual(len(result), 0)

    def test_delete_student_not_found(self):
        result = delete_student(self.records.copy(), 999)

        self.assertIsNone(result)

    # UPDATE MARKS
    def test_update_marks(self):
        result = update_marks(self.records.copy(), 101, 95)

        self.assertEqual(result[0]["Marks"], 95)

    def test_update_marks_not_found(self):
        result = update_marks(self.records.copy(), 999, 95)

        self.assertIsNone(result)
    @patch("studentmanage.fh.save_data", return_value=False)
    def test_update_marks_save_failure(self, mock_save):
        test_records = [
        {"Name": "Arif", "Roll_no": 101, "Section": "A", "Marks": 85}
    ]

        with patch("studentmanage.fh.load_data", return_value=test_records):
            manager = StudentManager()
        original_records = deepcopy(manager.records)
        result = manager.update_marks(101, 95)

        self.assertFalse(result)
        self.assertEqual(manager.records, original_records)
        mock_save.assert_called_once_with([
    {"Name": "Arif", "Roll_no": 101, "Section": "A", "Marks": 95}
])
    @patch("studentmanage.fh.save_data", return_value=True)
    def test_update_marks_save_success(self, mock_save):
        test_records = [
            {"Name": "Arif", "Roll_no": 101, "Section": "A", "Marks": 85}
        ]

        with patch("studentmanage.fh.load_data", return_value=test_records):
            manager = StudentManager()

        result = manager.update_marks(101, 95)

        self.assertTrue(result)
        self.assertEqual(manager.records[0]["Marks"], 95)
        mock_save.assert_called_once_with([
            {"Name": "Arif", "Roll_no": 101, "Section": "A", "Marks": 95}
        ])
if __name__ == "__main__":
    unittest.main()
