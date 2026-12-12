import os

LINE = "My phone died at 1% right after 'on my way', so I've technically been arriving for three hours."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
