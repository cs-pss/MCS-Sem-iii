import os
source = input("Enter source file name: ")
destination = input("Enter destination file name: ")

if not os.path.exists(source):
    print("Source file does not exist.")
    data = input("Enter data: ")

    with open(source, "w") as f:
        f.write(data)
with open(source, "r") as f:
    data = f.read()

if os.path.exists(destination):
    choice = input("Destination file exists. Overwrite? (y/n): ")

    if choice.lower() != "y":
        print("Program stopped.")
        exit()

encrypted = ""

for ch in data:
    if ch.isalpha():
        encrypted += chr(ord(ch) + 3)
    else:
        encrypted += ch
with open(destination, "w") as f:
    f.write(encrypted)

print("File encrypted successfully!")

