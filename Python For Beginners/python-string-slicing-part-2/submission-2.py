def first_n_characters(s: str, n: int) -> str:
    print(s[:n])


def last_n_characters(s: str, n: int) -> str:
    print(s[len(s)-n+1:])


# do not modify below this line
print(first_n_characters("NeetCode", 3))
print(first_n_characters("NeetCode", 4))
print(first_n_characters("NeetCode", 8))

