from pymongo import MongoClient

client = MongoClient(
    "mongodb+srv://ashwanth:Ashwanth123@cluster0.n4lkl5x.mongodb.net/CollegeDB?retryWrites=true&w=majority&appName=Cluster0"
)

print("Connected Successfully")


db = client["CollegeDB"]
print("Database Created")



students = db["Students"]
print("Collection Created")

# Delete all existing records
students.delete_many({})

students.insert_many([
    {"name": "Ashwanth", "age": 22, "course": "CSE"},
    {"name": "Rahul", "age": 21, "course": "ECE"},
    {"name": "Sai", "age": 20, "course": "IT"}
])

print("Records Inserted")





for student in students.find():
    print(student)


for student in students.find({"course": "CSE"}):
    print(student)




for student in students.find().sort("age", 1):
    print(student)





for student in students.find().sort("age", -1):
    print(student)



students.delete_one({"name": "Rahul"})
print("Record Deleted")