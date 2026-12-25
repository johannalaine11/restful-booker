# try_faker.py (временный файл для экспериментов)

from faker import Faker

# Создаем генератор с английской локалью
fake = Faker('en_US')

# Генерируем разные данные
print("=== Имена ===")
for _ in range(5):
    print(f"{fake.first_name()} {fake.last_name()}")

print("\n=== Числа ===")
for _ in range(5):
    print(fake.random_int(min=100, max=5000))

print("\n=== Даты ===")
for _ in range(5):
    print(fake.date_between(start_date='today', end_date='+30d'))

print("\n=== Булевы значения ===")
for _ in range(5):
    print(fake.boolean())