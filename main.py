import hashlib
import os
import sys

print("Fayl yaxlitligini tekshirish uchun faylning to'liq manzilini kiriting:")
while True:
    path=input("Fayl manzili:\n->").strip()
    if path=="<exit>": sys.exit(0)
    else:
        if os.path.isabs(path):
            if os.path.exists(path):
                break
            else: print("Bunday fayl mavjud emas!!!")
        else:
            print("Manzilni noto'g'ri kiritdingiz, qayta kiriting!")

old_hash=input("Faylning namunaviy hash qiymatini kiriting:\n->")

with open(path,"rb") as file:
    hash=hashlib.sha256()
    hash.update(file.read())

if old_hash.lower()==hash.hexdigest().lower():
    print("Fayl o'zgartirilmagan")
else: print("Fayl o'zgaritirilgan")