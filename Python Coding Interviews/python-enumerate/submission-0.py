from typing import List


def get_index_of_seven(nums: List[int]) -> int:
    for i, number in enumerate(nums):
        if number == 7:
            return i
    return -1

def get_dist_between_sevens(nums: List[int]) -> int:
    first_i = -1
    second_i = -1
    for i, num in enumerate(nums):
        if num == 7 and first_i < 0 :
            first_i = i
        elif num == 7 and second_i < 0:
            second_i = i
            break

    return second_i - first_i            



# do not modify below this line
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 8, 9]))
print(get_index_of_seven([2, 4, 7, 5, 7, 8, 4, 2]))

print(get_dist_between_sevens([1, 2, 7, 4, 5, 6, 7, 8, 9]))
print(get_dist_between_sevens([2, 7, 7, 7, 8]))
print(get_dist_between_sevens([7, 4, 8, 4, 2, 7]))
