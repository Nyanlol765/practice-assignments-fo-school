def linear_search(items, target):
    index = 0
    found = False
    while found == False and index < len(items):
        if target == items[index]:
            found = True
            print ("found at position", index+1)
        index += 1
    if found == False:
        print("Not found")
generalRepeat = True
smallRepeat = "Y"
while generalRepeat == True:
    query = input("What would you like to search for? ")
    linear_search (["dingus", "fingus", "tingus", "sustingus", "wingus"], query)
    
    while smallRepeat.lower() != "y" or smallRepeat.lower() != "N":
        smallRepeat = input("Try again? (Y/N) ")    
        if smallRepeat.lower() != "y" and smallRepeat.lower() != "n":
            print("invalid response - answer Y or N")
        elif smallRepeat.lower() == "n":
            generalRepeat = False
        else:
