import time
import sys

def type_line(line, delay=0.08):
    """Print each character smoothly with delay"""
    for char in line:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()  # move to next line

print("🎶 MANTRA 🎶\n")
time.sleep(1)

lyrics = [
    "Dheerе dheere tu mere lafzon mеin aaya hai",
"Tujhko hi to chupke se man mein laaya hai",
"Dheere dheere tu mere lafzon mein aaya hai",
"Tujhko hi to chupke se man mein laaya hai",

"Raahon pe teri main jaaun bikhar",
"Agar saath mere tu hai humsafar",
    
    
]

for line in lyrics:
    type_line(line, delay=0.08)  # you can increase/decrease for speed
    time.sleep(0.8)  # pause between lines
