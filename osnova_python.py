# №1.1
def count_vowels(text):
    vowels = 'aeiou'
    count = 0

    text_lower = text.lower()

    for char in text_lower:
        if char in vowels:
            count += 1

    return count


def simple_tests():
    result1 = count_vowels("hello")
    print(f"Тест 1: 'hello' -> {result1}")

    result3 = count_vowels("")
    print(f"Тест 2: '' -> {result3}")

    result4 = count_vowels("aeiou")
    print(f"Тест 3: 'aeiou' -> {result4}")

    print("=" * 30)

if __name__ == "__main__":
    simple_tests()

# №1.2
def has_unique_chars(string):
    seen_chars = set()

    for char in string:
        if char in seen_chars:
            return False
        seen_chars.add(char)

    return True


def simple_tests():
    result1 = has_unique_chars("hello")
    print(f"Тест 1: 'hello' -> {result1}")

    result2 = has_unique_chars("")
    print(f"Тест 2: '' -> {result2}")

    result3 = has_unique_chars("world")
    print(f"Тест 3: 'world' -> {result3}")

    print("=" * 30)

if __name__ == "__main__":
    simple_tests()

# №1.3
def count_bits(n):
    if n < 0:
        raise ValueError("Число должно быть положительным")

    return bin(n).count('1')


def simple_tests():
    result1 = count_bits(0)
    print(f"Тест 1: 0 -> {result1} (ожидается: 0)")

    result2 = count_bits(1)
    print(f"Тест 2: 1 -> {result2} (ожидается: 1)")

    result3 = count_bits(2)
    print(f"Тест 3: 2 -> {result3} (ожидается: 1)")

    result4 = count_bits(3)
    print(f"Тест 4: 3 -> {result4} (ожидается: 2)")

    print("=" * 30)

if __name__ == "__main__":
    simple_tests()

# №1.4
def persistence(n):
    if n < 0:
        raise ValueError("Число должно быть положительным")

    if n < 10:
        return 0

    # Вычисляем произведение цифр
    product = 1
    for digit in str(n):
        product *= int(digit)

    return 1 + persistence(product)


def simple_tests():
    result1 = persistence(39)
    print(f"Тест 1: 39 -> {result1} (ожидается: 3)")
    print("  39 → 3*9=27 → 2*7=14 → 1*4=4")

    result2 = persistence(4)
    print(f"Тест 2: 4 -> {result2} (ожидается: 0)")
    print("  Число уже однозначное")

    result3 = persistence(999)
    print(f"Тест 3: 999 -> {result3} (ожидается: 4)")
    print("  999 → 9*9*9=729 → 7*2*9=126 → 1*2*6=12 → 1*2=2")

    print("=" * 30)

if __name__ == "__main__":
    simple_tests()

# №1.5
import math


def rmse(vector1, vector2):
    if len(vector1) != len(vector2):
        raise ValueError("Векторы должны быть одинаковой длины")

    if len(vector1) == 0:
        raise ValueError("Векторы не могут быть пустыми")

    n = len(vector1)
    sum_squared_errors = 0.0

    for i in range(n):
        error = vector1[i] - vector2[i]
        sum_squared_errors += error ** 2

    return math.sqrt(sum_squared_errors / n)


def simple_tests():
    vec1 = [1, 2, 3, 4, 5]
    vec2 = [1, 2, 3, 4, 5]
    result1 = rmse(vec1, vec2)
    print(vec1, vec2)
    print(f"Тест 1: {result1:.6f}")

    vec3 = [1, 2, 3, 4, 5]
    vec4 = [3, 5, 7, 9, 11]
    result2 = rmse(vec3, vec4)
    print(vec3, vec4)
    print(f"Тест 2: {result2:.6f}")

    vec5 = [1, 2, 3, 4, 5]
    vec6 = [4, 5, 6, 7, 8]
    result3 = rmse(vec5, vec6)
    print(vec5, vec6)
    print(f"Тест 3: {result3:.6f}")

    print("=" * 30)

if __name__ == "__main__":
    simple_tests()

#№1.6
def prime_factors(n):
    if n < 2:
        return f"({n})"

    factors = {}
    temp = n
    divisor = 2

    while divisor * divisor <= temp:
        while temp % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            temp //= divisor
        divisor += 1 if divisor == 2 else 2

    if temp > 1:
        factors[temp] = factors.get(temp, 0) + 1

    return "".join(
        f"({p})" if power == 1 else f"({p}**{power})"
        for p, power in sorted(factors.items())
    )


def test_prime_factors():
    result1 = prime_factors(7)
    print(f"Тест 1: 7 -> '{result1}'")

    result1 = prime_factors(150)
    print(f"Тест 2: 150 -> '{result1}'")

    result1 = prime_factors(57)
    print(f"Тест 3: 57 -> '{result1}'")

    print("=" * 30)


if __name__ == "__main__":
    test_prime_factors()

# №1.7
def pyramid_count(n):
    if n <= 0:
        return "It is impossible"

    k = 1
    while True:
        total = k * (k + 1) * (2 * k + 1) // 6
        if total == n:
            return k
        elif total > n:
            return "It is impossible"
        k += 1


def simple_tests():
    result1 = pyramid_count(5)
    print(f"Тест 1: 5 -> {result1}")

    result2 = pyramid_count(1)
    print(f"Тест 2: 1 -> {result2}")

    result3 = pyramid_count(30)
    print(f"Тест 3: 30 -> {result3}")

    result4 = pyramid_count(2)
    print(f"Тест 4: 2 -> {result4}")

    print("=" * 30)

if __name__ == "__main__":
    simple_tests()

# №1.8
def is_balanced_number(n):
    digits = str(n)
    length = len(digits)

    if length <= 2:
        return True
    if length % 2 == 0:
        left_part = digits[:length // 2 - 1]
        right_part = digits[length // 2 + 1:]
    else:
        left_part = digits[:length // 2]
        right_part = digits[length // 2 + 1:]

    return sum(map(int, left_part)) == sum(map(int, right_part))

def simple_tests():
    result1 = is_balanced_number(862)
    print(f"Тест 1: 862 -> {result1}")

    result2 = is_balanced_number(15)
    print(f"Тест 2: 15 -> {result2}")

    result3 = is_balanced_number(20)
    print(f"Тест 3: 20 -> {result3}")

    print("=" * 30)

if __name__ == "__main__":
    simple_tests()