for i in range(5):
    for j in range(5):
        if i == 2 or i == 2:
            print("*", end=" ")
        elif j == 2 or j == 2:
            print("*", end=" ")
        else:
            print("-", end=" ")
    print()

print("=================")

for x in range(5):
    for w in range(5):
        if x == 0 or x == 4:
            print("*", end=" ")
        elif w == 0 or w == 4:
            print("*", end=" ")
        else:
            print("-", end=" ")
    print()