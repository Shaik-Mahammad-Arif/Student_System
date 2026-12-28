from students import student_crud as crud
from students import file_handling as fh
class StudentManager:
    def __init__(self):
        self.records = fh.load_data()       # load data when ever calls

    def add_student(self,name,roll_no,section,marks):
        result = crud.add_student(self.records,name,roll_no,section,marks)
        if result:
            self.records = result 
            fh.save_data(self.records)
            return True
        return False

    def search_student(self,roll_no):
        return crud.search_student(self.records,roll_no)
        
    def delete_student(self,roll_no):
        result = crud.delete_student(self.records,roll_no)
        if result is not None:
            self.records = result
            fh.save_data(self.records)
            return True
        return False

    def update_marks(self,roll_no,marks):
        result = crud.update_marks(self.records,roll_no,marks)
        if result is not None:
            self.records = result
            fh.save_data(self.records)
            return True
        return False    

