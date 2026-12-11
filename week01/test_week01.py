from week01_problems import *


def test_reverse_string():
    assert reverse_string('hello') == 'olleh'
    assert reverse_string('') == ''

def test_is_palindrome():
    assert is_palindrome('racecar') == True
    assert is_palindrome('A man, a plan, a canal: Panama') == True
    assert is_palindrome('hello') == False

def test_count_vowels():
    assert count_vowels('Airtel') == 3
    assert count_vowels('rhythm') == 0

def test_find_max():
    assert find_max([3, 9, 2]) == 9
    assert find_max([-5, -1, -8]) == -1

def test_fizzbuzz():
    assert fizzbuzz(5) == ['1', '2', 'Fizz', '4', 'Buzz']
    assert fizzbuzz(15)[-1] == 'FizzBuzz'

def test_remove_duplicates():
    assert remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert remove_duplicates([]) == []

def test_sum_of_digits():
    assert sum_of_digits(1234) == 10
    assert sum_of_digits(0) == 0

def test_factorial():
    assert factorial(5) == 120
    assert factorial(0) == 1

def test_is_prime():
    assert is_prime(7) == True
    assert is_prime(1) == False
    assert is_prime(9) == False

def test_count_words():
    assert count_words('  hello   world  ') == 2
    assert count_words('') == 0

def test_second_largest():
    assert second_largest([4, 1, 4, 3]) == 3
    assert second_largest([5, 5]) == None

def test_capitalize_words():
    assert capitalize_words('hello world from python') == 'Hello World From Python'
