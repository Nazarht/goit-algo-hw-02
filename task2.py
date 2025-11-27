from __future__ import annotations

from collections import deque


def is_palindrome(text: str) -> bool:
    normalized = "".join(ch for ch in text.lower() if ch != " ")
    chars = deque(normalized)

    while len(chars) > 1:
        left = chars.popleft()
        right = chars.pop()
        if left != right:
            return False
    return True


def main() -> None:
    s = input("Введіть рядок для перевірки на паліндром: ")
    print("Паліндром" if is_palindrome(s) else "Не паліндром")


if __name__ == "__main__":
    main()