def remove_fourth_character(word: str) -> str:
    p1=word[0:3]
    p2=word[4:]
    p3=p1+p2
    return p3


# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
