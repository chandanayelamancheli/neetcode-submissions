from typing import List

def read_integers() -> List[int]:
    x=input()
    li=x.split(",")
    int_li=[]
    for i in li:
       int_li.append(int(i))

    return int_li

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
