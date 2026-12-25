def union_sets(FirstSet, SecondSet):
    return FirstSet.union(SecondSet)

SetOne = set(input("Enter the first set:").split(","))
SetTwo = set(input("Enter the first set:").split(","))

Union = union_sets(SetOne,SetTwo)
print(Union)