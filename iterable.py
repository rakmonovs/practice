print("===== Iterable objects & RANGE =====")
# Iterable objects > string, dict, tuple, list, range, map, filter
range_obj = range(3)  # Iterable object: range
print("range_obj:", range_obj)

for letter in "MIT":  # Iterable object: string
    print(f"the letter: {letter}")

for ele in range_obj:  # range 0 dan 2 gacha elementlarni beradi
    print(f"the element: {ele}")

print("===== DICTIONARY =====")
# Dictionary is JSON object! Asosiy dictionary: person
person = {"name": "Justin", "age": 25, "single": True}
# Asosiy dictionary: person_obj
person_obj = dict(name="Justin", age=25, single=True)

print(f"the person: {person}")
print(f"the person_obj: {person_obj}")
# method: get()
# name = person_obj["name"]
name = person_obj.get("name")
# get(): mavjud bo‘lmagan kalit uchun None qaytaradi
hobby = person_obj.get("hobby")
# get(): mavjud bo‘lmagan kalit uchun o‘rniga 0 qaytaradi
balance = person_obj.get("balance", 0)

print(f"the name: {name}, hobby: {hobby} and balance: {balance}")

del person_obj["single"]  # Dictionarydan "single" kalitini o‘chirish

for key in person_obj:  # person_obj — iterable dictionary; keylar bo‘yicha aylanadi
    print(f"the key: {key} > value {person_obj.get(key)}")

# XULOSA:
# 1. range() 0 dan 2 gacha bo‘lgan sonlar bilan ishladi.
# 2. Stringni har bir harfi bo‘yicha aylantirdik.
# 3. Dictdagi qiymatlarni get() metodi bilan o‘qidik.
# 4. get() mavjud bo‘lmagan kalit uchun None yoki berilgan default qiymatni qaytaradi.
# 5. del operatori bilan dictionarydan "single" kalitini o‘chirdik.
# 6. for siklida dictionaryning kalitlari bo‘yicha aylanish va qiymatlarni get() bilan ko‘rsatdik.
