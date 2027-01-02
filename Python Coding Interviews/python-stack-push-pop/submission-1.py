from typing import List


def reverse_list(arr: List[int]) -> List[int]:
    newli=[]
    for i in range(len(arr)):
        x=arr.pop()
        newli.append(x)
    return newli    


# do not modify below this line
print(reverse_list([1, 2, 3]))
print(reverse_list([3, 2, 1, 4, 6, 2]))
print(reverse_list([1, 9, 7, 3, 2, 1, 4, 6, 2]))
