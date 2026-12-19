# Практическая работа: словари и строки

# Задание 1. Очистка и регистр
text = "   Привет, Python!   "
text = text.strip()

print("Задание 1:")
print(text)
print(text.upper())
print(text.lower())


# Задание 2. Индексы и срезы
word = "программа"

print("\nЗадание 2:")
print(word[0])
print(word[-1])
print(word[:3])
print(word[::-1])


# Задание 3. split() и join()
text = "Иванов Иван Иванович"
parts = text.split()

print("\nЗадание 3:")
for word in parts:
    print(word)

result = " | ".join(parts)
print(result)


# Задание 4. Каталог товаров
goods = {"яблоко": 80, "груша": 120}

goods["слива"] = 150
goods["яблоко"] = 90
del goods["груша"]

print("\nЗадание 4:")
print(goods)
print(len(goods))


# Задание 5. Профиль студента
student = {"name": "Аня", "group": "ИВТ-21"}

print("\nЗадание 5:")
print(student["name"])
print(student.get("age", "не указан"))
print("group" in student)


# Задание 6. Успешные результаты
scores = {"Аня": 85, "Борис": 54, "Вера": 91}

print("\nЗадание 6:")
for name, score in scores.items():
    if score >= 60:
        print(name, "—", score)


# Задание 7. Сколько раз встречается каждый город?
text = "москва казань москва"
words = text.split()
counts = {}

print("\nЗадание 7:")
for word in words:
    counts[word] = counts.get(word, 0) + 1

for word, count in counts.items():
    print(word, count)
