from students import student_crud as crud
from students import file_handling as fh
from copy import deepcopy
class StudentManager:
    def __init__(self):
        self.records = fh.load_data()       # Load records when the manager is initialized

    def _save_changes(self, result):
        if result is not None and fh.save_data(result):
            self.records = result
            return True
        return False        
    
    def add_student(self,name,roll_no,section,marks):
        result = crud.add_student(deepcopy(self.records),name,roll_no,section,marks)
        return self._save_changes(result)

    def search_student(self,roll_no):
        return crud.search_student(self.records,roll_no)
        
    def delete_student(self,roll_no):
        result = crud.delete_student(deepcopy(self.records),roll_no)
        return self._save_changes(result)

    def update_marks(self,roll_no,marks):
        result = crud.update_marks(deepcopy(self.records),roll_no,marks)
        return self._save_changes(result)
    

