from collections import deque


def is_palindrome(text):
    normalized_text = text.lower().replace(" ", "")
    char_deque = deque(normalized_text)

    while len(char_deque) > 1:
        left_char = char_deque.popleft()
        right_char = char_deque.pop()

        if left_char != right_char:
            return False

    return True


def main():
    test_strings = [
        "level",
        "hello",
        "Race car",
        "Never odd or even",
    ]

    for text in test_strings:
        result = is_palindrome(text)
        print(f'"{text}" -> {result}')


if __name__ == "__main__":
    main()
