import json

students=[
{"id":"S101","name":"Arjun","marks":81},
{"id":"S102","name":"Ananya","marks":92},
{"id":"S103","name":"Meera","marks":88},
{"id":"S104","name":"Kiran","marks":95},
{"id":"S105","name":"Ravi","marks":76},
{"id":"S106","name":"Sneha","marks":69}
]

with open("Student.json","w") as f:
    json.dump(students,f,indent=2)

top=sorted([s for s in students if s["marks"]>80],
            key=lambda x:x["marks"],reverse=True)

print("=== Students scoring above 80 ===")

for s in top:
    print(s["name"],"-",s["marks"])

print("\nTotal selected students:",len(top))

