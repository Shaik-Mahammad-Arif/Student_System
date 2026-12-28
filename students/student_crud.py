
def add_student(records,name,roll_no,section,marks):

#Saving Records directly to file
    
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

def search_student(records,roll_no):
    for r in records:
        if r["Roll_no"] == roll_no:     #if same rolls are eqaul it return the current records
            return r

    return None    # returns empty or no change


#DELETING STUDENT

def delete_student(records,roll_no):
    for r in records:
        if r["Roll_no"] == roll_no:         # if rolls are same then
            records.remove(r)                  # remove current record
            
            return records                  # returns new data to save
    
    return None    # otherwise no change in records

#UPDATING MARKS

def update_marks(records,roll_no,marks):
    #SECOND METHOD WITHOUT ANY FUNCTION
    for r in records:
        if r["Roll_no"] == roll_no:     # checks
            r["Marks"] = marks
                                        # if same change marks
            return records                  #returns changed record to save
    return None    # if not returns old data to save




        
       