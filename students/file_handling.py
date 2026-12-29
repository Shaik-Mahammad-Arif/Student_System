# import studentmanage as sm
import os
import json
BASH = os.path.dirname(os.path.abspath(__file__))
file_name = os.path.join(BASH,"Student_Records.json")
def load_data() -> list[dict] | None:
    if not os.path.exists(file_name):
        return []
    
    try:
        with open(file_name,"r",encoding="utf-8") as f:
            new_data = json.load(f)
            if not isinstance(new_data, list):
                return []
            required = {"Name", "Roll_no", "Section", "Marks"}
            return [
                r for r in new_data
                    if isinstance(r, dict) and required.issubset(r)
                    and isinstance(r["Name"], str)
                    and isinstance(r["Roll_no"], int)   
                    and isinstance(r["Section"], str)
                    and isinstance(r["Marks"], (int, float))
                    and r["Roll_no"] > 0
                    and 0 <= r["Marks"] <= 100
                    and r["Name"].strip()
                    and r["Section"].strip()
]
        return new_data
    
    except json.JSONDecodeError:
         
        new_data = []
        return new_data
    
    except Exception as e:
        print(f"Exception is {e}")
        return []
    
def save_data(new_file: list[dict]) -> bool:
    temp_file = file_name + '.tmp'
    try:
        with open(temp_file, "w", encoding="utf-8") as f:
            json.dump(new_file, f, indent=4)
        os.replace(temp_file, file_name)
        return True
    except OSError as e:
        print(f"File saving failed: {e}")
        return False

