LINE = "Greek yogurt, cottage cheese, a chopped boiled egg, cucumber, cherry tomatoes, olive oil, chili flakes and lemon: creamy, crunchy, salty, bright, 40g protein, no cooking."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
