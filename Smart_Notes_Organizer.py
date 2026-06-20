# Smart Notes Organizer

print("================================")
print("SMART NOTES ORGANIZER")
print("================================")

###
sample_notes= [
    "IMPORTANT : Complete Python homeworks\n",
    "TO DO : Revise file Handling\n",
    "NOTES : read(n) previews characters\n",
    "IMPORTANT : Submit Assignment Today\n",
    "SKIP : This Line is not needed\n",
    "NOTES : readlines(n) stores lines in a file\n",
    "TO DO : Practice loops with files"
]

file = open("class_notes.txt","w")
file.writelines(sample_notes)
file.close()

print("Sample notes created  successfully")

file= open("class_notes.txt","r")
view = file.read(40)
file.close()

print("First 40 characters: ")
print(view)

print("Read all lines : ")
file = open("class_notes.txt","r")
lines = file.readlines()
file.close()

print("Total lines : ", len(lines))

for i in range(len(lines)):
    print(i+ 1, "->",lines[i].strip())


print("Filter lines with conditions ")

file = open("class_notes.txt","r")
for line in file:
    if line.startswith("SKIP"):
        print("Line skipped: ",line.strip())
    else:
        print("Kept: ",line.strip())

file.close()

print("Copy lines to a new file")

file = open("class_notes.txt","r")
lines = file.readlines()
file.close()

out_put = open("organized_notes.txt","w")
for line in lines:
    if line.startswith("IMPORTANT") or line.startswith("TO DO"):
        out_put.write(line)

out_put.close()

print("Selected lines copied to organized_notes.txt")


print("\nOrganized notes")
file = open("organized_notes.txt","r")

for line in file:
    print(line.strip())

file.close()

#
print("====================================")
print("SMART NOTES ORGANIZER SUMMARY")
print("read(n): Previewd first few characters.")
print("readlines(n): stored lines in a list.")
print("loop: Read the file line by line.")
print("Condition: Skipped line started with skip.")
print("Copy: Saved Important and TODO lines into a new file.")
print("=====================================")
