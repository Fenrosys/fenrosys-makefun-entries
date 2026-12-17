import os

line = "In 2030 your fridge will reject your snack request for insufficient context window."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)





