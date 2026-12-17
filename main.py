import os

line = "I only need one more dependency: the one that installs the other 4,000 and apologizes for them."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
