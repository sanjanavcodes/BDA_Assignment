
import os
import shutil

# Create university assignment directory
base = "university_assignments"
path = os.path.join(base, "CSE")

os.makedirs(path, exist_ok=True)

# Create assignment files
with open(os.path.join(path, "assignment1.txt"), "w") as f:
    f.write("CSE Assignment 1")

with open(os.path.join(path, "assignment2.txt"), "w") as f:
    f.write("CSE Assignment 2")

print("University assignment storage created.")

# Display stored files
print("\nStored files:")

for root, dirs, files in os.walk(base):
    for file in files:
        print(os.path.join(root, file))

# Copy assignment1.txt
shutil.copy(
    os.path.join(path, "assignment1.txt"),
    os.path.join(path, "assignment1_copy.txt")
)

print("\nFile copy operation completed.")
print("Storage simulation completed successfully.")
