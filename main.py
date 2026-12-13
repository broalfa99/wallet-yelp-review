import os

LINE = "★☆☆☆☆ Checked in with $200 on payday, checked out by 2am with a parking ticket, two energy drinks, and a language app teaching him to say 'broke' in Spanish."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
