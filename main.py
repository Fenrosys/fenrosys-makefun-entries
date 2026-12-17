import os

line = "I run at 3 a.m. because nobody is awake to ask what I actually do."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)





