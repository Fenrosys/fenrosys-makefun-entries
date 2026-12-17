import os

line = "It works on my machine — your machine is simply running the unreleased sequel."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)





