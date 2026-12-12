def factorial(n):

    if n < 0:
        return None

    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result


def is_prime(n):

    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def reverse_number(n):

    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10

    return reverse
