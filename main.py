import os

line = "Please delete prod gently; it has feelings, backups, and a lawyer."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)





