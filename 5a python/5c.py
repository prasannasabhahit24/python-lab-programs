import csv 
students = [] 
unique_results = set() 
with open("student.csv", "r") as file: 
  reader = csv.reader(file) 
  next(reader) 
  for row in reader: 
      name = row[0].upper()     # string operation 
      usn = row[1] 
      marks = [int(row[2]), int(row[3]), int(row[4])]  # list 
      total = sum(marks) 
      result = "Pass" if total >= 150 else "Fail" 
      unique_results.add(result) 
      student = {                                                                                        
       "Name": name, 
        "USN": usn, 
        "Marks": marks, 
        "Total": total 
      } 
      students.append(student) 
students_tuple = tuple(students)                                                                  
print("\nStudent Records:") 
for s in students_tuple: 
 print(s) 
print("Unique Results:", unique_results)