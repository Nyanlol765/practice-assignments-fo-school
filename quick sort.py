def quick_sort(listy):
    if len(listy) <= 1:
        return listy

    pivot = listy[0]
    left = []
    right = []

    for i in listy[1:]:
        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    return(quick_sort(left) + [pivot] + quick_sort(right))
print(quick_sort([5, -99, 21, 4, 999, 3, 77]))
