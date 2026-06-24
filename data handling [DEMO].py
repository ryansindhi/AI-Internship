#Data handling 1
'''
#Log info in a file
with open("grocery.txt","a") as file:
    file.write("Customer left\n")

print ("File updated\n")
'''


'''
#Display a file
with open("story.txt","r") as file:
    data = file.read()

print (data)
'''



#CSV file
import csv
with open("students.csv","r") as file:
    reader = csv.reader(file)
    for row in reader:
        print (row)



'''
import json

student = {"name":"john",
           "score":"100"}

with open("student.json","w") as file:
    json.dump(student, file) 
'''