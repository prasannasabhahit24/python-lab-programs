def rotate_list(ls, k):
    if k <= 0:
        return ls
    result = list(ls)   # copy the list, do not change original
    k = k % len(result) # handle k larger than list length
    for i in range(k):
        last = result[-1]
        result = [last] + result[:-1]
    return result

print(rotate_list([1,2,3,4,5], 1))
print(rotate_list([1,2,3,4,5], 3))
print(rotate_list([1,2,3,4,5], 12))
