from typing import List


def get_index_of_seven(nums: List[int]) -> int:
    k=0
    for i,n in enumerate(nums):
        k=i
        if n== 7:
          break
        else:
            k=-1

    return k 
    


def get_dist_between_sevens(nums: List[int]) -> int:
    k1=0
    k2=0
    x=0
    for i,n in enumerate(nums):
        if n==7:
            k1=i
            x+=1
            if x==1:
                k2=k1
                if x==2:
                  return k1-k2


            
              
               




# do not modify below this line
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 8, 9]))
print(get_index_of_seven([2, 4, 7, 5, 7, 8, 4, 2]))

print(get_dist_between_sevens([1, 2, 7, 4, 5, 6, 7, 8, 9]))
print(get_dist_between_sevens([2, 7, 7, 7, 8]))
print(get_dist_between_sevens([7, 4, 8, 4, 2, 7]))
