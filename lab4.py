import random
from math import gcd

def legendre_symbol(a, p):
    """Вычисляет символ Лежандра (a/p)."""
    ls = pow(a % p, (p - 1) // 2, p)
    if ls == p - 1:
        return -1
    return ls

def jacobi_symbol(a, n):
    """Вычисляет символ Якоби (a/n)."""
    if n <= 0 or n % 2 == 0:
        return 0
    a = a % n
    result = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            r = n % 8
            if r == 3 or r == 5:
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0

def is_prime(num):
    """Простая проверка простоты (детерминированная для малых чисел)."""
    if num < 2:
        return False
    if num in (2, 3):
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(num ** 0.5) + 1, 2):
        if num % i == 0:
            return False
    return True

def generate_prime(start=100, end=300):
    """Генерация случайного простого числа в диапазоне."""
    while True:
        p = random.randint(start, end)
        if is_prime(p):
            return p

def generate_keys():
    """Генерация ключей согласно методичке."""
    p = generate_prime(100, 300)
    q = generate_prime(100, 300)
    while p == q:
        q = generate_prime(100, 300)
    n = p * q

    # выбираем псевдокорень y (невычет по n, но с символом Якоби = 1)
    while True:
        y = random.randint(2, n - 1)
        if gcd(y, n) != 1:
            continue
        if jacobi_symbol(y, n) == 1:
            # проверим, что y — квадр. невычет по p или q
            if legendre_symbol(y, p) == -1 and legendre_symbol(y, q) == -1:
                break

    public_key = (n, y)
    private_key = (p, q)
    return public_key, private_key

def encrypt(public_key, message_bits):
    """Шифрование битового сообщения."""
    n, y = public_key
    ciphertext = []
    for bit in message_bits:
        x = random.randint(2, n - 1)
        if gcd(x, n) != 1:
            continue
        if bit == 0:
            c = pow(x, 2, n)
        else:
            c = (y * pow(x, 2, n)) % n
        ciphertext.append(c)
    return ciphertext

def decrypt(private_key, ciphertext):
    """Дешифрование и восстановление битового сообщения."""
    p, q = private_key
    message_bits = []
    for c in ciphertext:
        e = legendre_symbol(c, p)
        bit = 0 if e == 1 else 1
        message_bits.append(bit)
    return message_bits


if __name__ == "__main__":
    public_key, private_key = generate_keys()
    print(f"Открытый ключ: {public_key}")
    print(f"Закрытый ключ: {private_key}")

    message = [1, 0, 1, 1, 0, 1]
    print(f"\nИсходное сообщение: {message}")

    cipher = encrypt(public_key, message)
    print(f"Шифротекст: {cipher}")

    decrypted = decrypt(private_key, cipher)
    print(f"Расшифрованное сообщение: {decrypted}")
