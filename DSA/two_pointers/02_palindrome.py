def is_palindrome(s: str) -> bool:
    # Step 1: Keep only letters and numbers, and convert to lowercase.
    cleaned = ""

    for char in s:
        if char.isalnum():
            cleaned += char.lower()

    # Step 2: Initialize two pointers.
    left = 0
    right = len(cleaned) - 1

    # Step 3: Compare characters from both ends.
    while left < right:

        if cleaned[left] != cleaned[right]:
            return False

        left += 1
        right -= 1

    return True


print(is_palindrome("A man, a plan, a canal: Panama"))