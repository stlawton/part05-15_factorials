def factorials(n: int):
    factorial_dictionary = {}
    number = 1
    while number <= n:
        factorial = 1
        for item in range(1, number + 1):
            factorial *= item
        factorial_dictionary[number] = factorial
        number += 1
    return factorial_dictionary

if __name__ == "__main__":
    k = factorials(5)
    print(k[1])
    print(k[3])
    print(k[5])