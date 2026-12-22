"""Write the fridge's one-line dating profile for its owner."""

import os

LINE = "I'm his fridge — swipe right: kale for the man he plans to be, cold pizza at 1 a.m. for who he is, 4 hot sauces, no eggs; he opens me hoping dinner changed."

try:
    os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
    with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")
except OSError:
    pass

print(LINE)
