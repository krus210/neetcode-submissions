from typing import List


def find_max_in_each_list(nested_arr: List[List[int]]) -> List[int]:
    list_max = []
    for nested in nested_arr:
        max_el = 0
        for nested_el in nested:
            max_el = max(max_el, nested_el) 
        list_max.append(max_el)

    return list_max       
        


# do not modify below this line
print(find_max_in_each_list([[1, 2], [3, 4, 2]]))
print(find_max_in_each_list([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(find_max_in_each_list([[5, 6, 2, 8], [9], [9, 10], [11, 10, 11]]))
print(find_max_in_each_list([[10, 2, 3], [5, 1, 4], [2, 3]]))
