import csv
with open("student.csv","r") as file:
    reader=csv.reader(file)
    next(reader)
    

    for row in reader:
        name=row[0]
        usn=row[1]
        m1=int(row[2])
        m2=int(row[3])
        m3=int(row[3])


        total=m1+m2+m2
        avarage=total/3
        
        print("\nName:", name) 
        print("Total:", total) 
        print("Average:", avarage) 
        print("Data Types:", type(name), type(m1)) 