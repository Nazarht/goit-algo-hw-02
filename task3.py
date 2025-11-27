from __future__ import annotations

from typing import Dict, List


def are_brackets_symmetric(expression: str) -> bool:
    opening_to_closing: Dict[str, str] = {"(": ")", "[": "]", "{": "}"}
    closing_to_opening: Dict[str, str] = {")": "(", "]": "[", "}": "{"}
    
    stack: List[str] = []

    for ch in expression:
        if ch in opening_to_closing:
            stack.append(ch)
        elif ch in closing_to_opening:
            if not stack or stack[-1] != closing_to_opening[ch]:
                return False
            stack.pop()

    return len(stack) == 0


def main() -> None:
    """
    Завдання 3 (необов'язково):
    Зчитує вираз і повідомляє, чи симетричні дужки.
    """
    expr = input("Введіть вираз із розділювачами (), [], {}: ")
    result = "Симетрично" if are_brackets_symmetric(expr) else "Несиметрично"
    print(f"{expr}: {result}")


if __name__ == "__main__":
    main()


