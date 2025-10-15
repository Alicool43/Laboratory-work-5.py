                                                                     # Alybaev Alikhan Lab 5
# Python RegEx exercises
# Task 1:
import re  

pattern = r'ab*'

string = input("Введите строку: ")

if re.fullmatch(pattern, string):
    print("Строка соответствует шаблону: 'a' за которой идут ноль или более 'b'")
else:
    print("Строка НЕ соответствует шаблону")

# Task 2:
import re 

pattern = r'ab{2,3}'

string = input("Введите строку: ")

if re.fullmatch(pattern, string):
    print("Строка соответствует шаблону: 'a' за которой идут 2 или 3 'b'")
else:
    print("Строка НЕ соответствует шаблону")

# Task 3:
import re  

pattern = r'[a-z]+_[a-z]+'

string = input("Введите строку: ")

matches = re.findall(pattern, string)

if matches:
    print("Найденные последовательности:", matches)
else:
    print("Подходящих последовательностей не найдено.")

# Task 4:
import re  

pattern = r'[A-Z][a-z]+'

string = input("Введите строку: ")

matches = re.findall(pattern, string)

if matches:
    print("Найденные последовательности:", matches)
else:
    print("Подходящих последовательностей не найдено.")

# Task 5:
import re 

pattern = r'a.*b$'

string = input("Введите строку: ")

if re.fullmatch(pattern, string):
    print("Строка соответствует шаблону: начинается с 'a' и заканчивается на 'b'")
else:
    print("Строка НЕ соответствует шаблону")

# Task 6:
import re  

text = input("Введите строку: ")

result = re.sub(r'[ ,.]', ':', text)

print("Результат:", result)

# Task 7:
import re  

text = input("Введите строку в формате snake_case: ")

def snake_to_camel(s):
    parts = s.split('_')
    return parts[0] + ''.join(word.capitalize() for word in parts[1:])

result = snake_to_camel(text)

print("Строка в camelCase формате:", result)

# Task 8:
import re  

text = input("Введите строку: ")

result = re.findall(r'[A-Z][^A-Z]*', text)

print("Результат разбиения:", result)

# Task 9:
import re

text = input("Введите строку: ")

result = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)

print("Результат:", result)

# Task 10:
import re 

text = input("Введите строку в формате camelCase: ")

result = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', text).lower()

print("Строка в формате snake_case:", result)