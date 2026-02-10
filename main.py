from DatabaseModule import Database
import csv

file_path = "C:/Users/21626/Desktop/testDatabase.csv"
test = [
    ["name", "age", "score"],
    ["aziz", 21, 100],
    ["hamma", 30, 200]
        ]
db = Database()
db.create_table("ForTest", file_path)
print(db.ForTest.display())



