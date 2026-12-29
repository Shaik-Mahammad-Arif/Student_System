from typing import TypedDict
class Student:
    def __init__(self, name: str, roll_no: int, section: str, marks: float):
        self.name = name
        self.roll_no = roll_no
        self.section = section
        self.marks = marks
def add_student(records: list[Student], name: str, roll_no: int, section: str, marks: float) -> list [Student] | None:

    
    for r in records:
        if r["Roll_no"] == roll_no:     
                  
            return None                  #no change if record is existed
    records.append(
        {"Name":name,
         "Roll_no":roll_no,
         "Section":section,
         "Marks":marks}
        )
    
    return records         
      
# SEARCHING ID 

def search_student(records: list[Student], roll_no: int) -> Student | None:
    for r in records:
        if r["Roll_no"] == roll_no:     #if same rolls are eqaul it return the current records
            return r

    return None    # returns empty or no change


#DELETING STUDENT

def delete_student(records: list[Student], roll_no: int) -> list[Student] | None:
    for r in records:
        if r["Roll_no"] == roll_no:         # if rolls are same then
            records.remove(r)                  # remove current record
            
            return records                  # returns new data to save
    
    return None    # otherwise no change in records

#UPDATING MARKS

def update_marks(records: list[Student], roll_no: int, marks: float) -> list[Student] | None:

    for r in records:
        if r["Roll_no"] == roll_no:     # checks
            r["Marks"] = marks
                                        # if same change marks
            return records                  #returns changed record to save
    return None    # if not returns old data to save




        
       