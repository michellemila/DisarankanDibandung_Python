import time
import sys
import os
import random

warna_list = [
    "#89CFF0",
]

judul = "Disarankan Di Bandung - Dongker"

lyrics = [
    ("Bajingan keparat", 0.25),
    ("Baiknya mreka masuk neraka", 0.10),
    ("Untungnya...", 0.10),
    ("ku bertemu denganmu", 0.06),
    ("Di sela sempit hidup ini", 0.09),
    ("Di Bandung di sana", 0.15),
    ("Kulihat wajah yang lain", 0.11),
    ("Di Bandung di mana", 0.17),
    ("Gerangan dia berada", 0.10)
]

print (">>> memutar track lagu : Disarankan Di Bandung - dongker <<<")
time.sleep(1)
for line, speed in lyrics:
    for char in line :
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()
    time.sleep(1.2)