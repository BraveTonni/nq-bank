def luhn_check_digit(payload: str) -> int:
    digits = [int(ch) for ch in payload]

    for i in range(len(digits) - 1, -1, -2):
        digits[i] *= 2

        if digits[i] > 9:
            digits[i] -= 9

    return (10 - sum(digits) % 10) % 10


def luhn_valid(number: str) -> bool:
    if not number.isdigit() or len(number) < 2:
        return False

    digits = [int(ch) for ch in number]
    checksum = digits.pop()

    return luhn_check_digit("".join(str(d) for d in digits)) == checksum
