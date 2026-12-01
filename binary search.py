def binary_search(items, search_item):
    found = False
    first = 0
    last = len(items) - 1
    midpoint = 0
    while first <= last and found == False:
        midpoint = (first+last)//2
        if items[midpoint] == search_item:
            print("found at position", midpoint+1)
            return True
            found = True
        elif items[midpoint] < search_item:
            first = midpoint + 1
        else:
            last = midpoint - 1
    return False
binary_search (["1 potato", "2 potato", "3 potato", "4", "5 potato", "6 potato", "7 potato", "more"],"5 potato")
