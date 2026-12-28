import re
from pathlib import Path

class registration():
    print("Want to register the student's data.\n\tThis program makes the txt file of grade.\n\tHaving all data of students.\n\tIt has one disadvantage that you need to run program again for different grades.\n")
    SchoolName= input("\nEnter the school name:")
    
    print(f"\nThe Institution is {SchoolName}.") 
    classes= input("\nEnter the class along with with section:")
    
    output_dir = Path(__file__).resolve().parent / "registration_records"
    output_dir.mkdir(exist_ok=True)
    safe_class_name = re.sub(r"[^A-Za-z0-9_-]+", "_", classes).strip("_") or "class"
    with (output_dir / f"{safe_class_name}.txt").open("a", encoding="utf-8") as f:
        f.write("Name \t\t Father_Name \t\t Contact \t\t Serial No. \t\t Gender")
        
        while True:
            name = input("\nEnter full name of student (0 to exit):")
            if name =="0":
                break
            father_name = input("\nEnter father_name of student:")
            contact = input("\nEnter phone no. of student:")
            serial = input("\nEnter the serial number of student:")
            gender = input("\nEnter the gender of student:")
            
            f.write(f"\n {name} \t\t {father_name} \t\t {contact} \t\t {serial} \t\t {gender}")

f=registration()



























