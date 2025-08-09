import string
from itertools import product

password = 'rtt'

for attempt in product(string.ascii_lowercase, repeat=3):
    guess = ''.join(attempt)
    print('Пробуем:', guess),
    if guess == password:
        print("Пароль найден:", guess)
        break